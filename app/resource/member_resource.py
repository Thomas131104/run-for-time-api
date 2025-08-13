from app.extensions import cache, db
from app.utils.interface_resource import InterfaceResource
from app.utils.validate_member import validate_member_post, validate_member_put
from app.utils.normalize import normalize_nickname



from flask import Blueprint
from flask_restful import request, Api
from sqlalchemy.types import JSON
from typing import Optional, List
import enum
import json



class MemberRole(enum.Enum):
    """Vai trò của người chơi trong chương trình."""
    CAST = "CAST"
    GUEST = "GUEST"



class MemberTeam(enum.Enum):
    """Đội của mỗi thành viên (Do trong chương trình gốc có 2 đội là xanh và cam nên giữ nguyên 2 đội này, không bổ sung đội khác) """
    BLUE = "BLUE"
    ORANGE = "ORANGE"



class MemberModel(db.Model):
    """
    Thông tin về các người chơi trong 'Đấu trường gia tốc'.

    Attributes:
        id (int): ID của người chơi.
        name (str): Tên thật của người chơi.
        nickname (str): Tên trong chương trình.
        role (MemberRole): Vai trò (CAST hoặc GUEST).
        job (List[str] | None): Danh sách nghề nghiệp thực tế.
        status (bool): True nếu còn tham gia, False nếu không.
        team (MemberTeam): Đội (BLUE hoặc ORANGE)
    """

    __tablename__ = "member"

    id: int = db.Column(db.Integer, primary_key=True)
    name: str = db.Column(db.String(255), nullable=False)
    nickname: str = db.Column(db.String(255), nullable=False)
    role: MemberRole = db.Column(db.Enum(MemberRole), default=MemberRole.GUEST, nullable=False)
    job: Optional[List[str]] = db.Column(JSON, nullable=True)
    status: bool = db.Column(db.Boolean, default=True, nullable=False)
    team: MemberTeam = db.Column(db.Enum(MemberTeam, nullable=False))


    def __repr__(self) -> str:
        """Trả về JSON string của đối tượng."""
        return json.dumps(self.to_dict(), ensure_ascii=False)
    
    
    def to_dict(self) -> dict:
        """Chuyển đối tượng sang dict (dùng cho API)."""
        return {
            "id": self.id,
            "name": self.name,
            "nickname": self.nickname,
            "team": self.team,
            "role": self.role.value if self.role else None,
            "job": self.job,
            "status": self.status
        }



member_app = Blueprint("member", __name__)
api = Api(member_app)



class MemberResource(InterfaceResource):

    def post(self):
        # B1: Lấy dữ liệu
        data = request.get_json(force=True)


        # B2: Kiểm tra xem member đã tồn tại chưa (cache trước, DB sau)
        nickname_normalized = normalize_nickname(data.get("nickname") or data.get("name"))

        # Kiểm tra cache
        if cache.get(f"member_name:{nickname_normalized}"):
            return self.conflict(f"Member '{nickname_normalized}' đã tồn tại (cache)")

        # Kiểm tra DB
        if MemberModel.query.filter_by(nickname=nickname_normalized).first():
            return self.conflict(f"Member '{nickname_normalized}' đã tồn tại (db)")


        # B3: Validate dữ liệu và trả về lỗi nếu được
        if not validate_member_post(data):
            return self.bad_request("Dữ liệu không hợp lệ")


        # B4: Chuẩn hóa dữ liệu trước khi đưa vào DB
        new_member = MemberModel(
            name = data.get("name") or None,
            nickname = nickname_normalized if nickname_normalized else normalize_nickname(data.get("name")),
            role = MemberRole(data.get("role")),
            job = data.get("job") or None,
            team = MemberTeam(data.get("team"))
        )


        # B5: Thêm vào db
        db.session.add(new_member)
        db.session.commit()


        # B6: Thêm vào cache
        cache.set(f"member:{new_member.id}", new_member.to_dict())
        cache.set(f"member_name:{nickname_normalized}", new_member.id)


        # B7: Trả về thành công (Không trả data, nên dùng phương thức created)
        return self.created(message="Tạo member thành công")
        
        



    def get(self, member_id=None):
        if member_id:
            # Nếu truyền member_id, truy xuất thông tin về nhân vật mang id đó
            # SELECT * FROM Member WHICH id = member_id
            member = MemberModel.query.get(member_id)
            if not member:
                return self.not_found(error="Không tìm thấy member.")
            return self.successful(data=member.to_dict())
        
        else:
            # Nếu không, truy xuất tất cả thông tin của toàn bộ nhân vật
            # SELECT * FROM Member
            members = MemberModel.query.all()
            return self.successful(data=[m.to_dict() for m in members])
        
        return self.unreachable()


    def put(self, member_id):
        # B1: Kiểm tra người dùng đã truyền member_id chưa, nếu chưa thì báo lỗi
        if not member_id:
            return self.bad_request("Lỗi không truyền ID")
        
        data = request.get_json(force=True)
        nickname_normalized = normalize_nickname(data.get("nickname") or data.get("name"))

        # B2a: Kiểm tra trong cache
        cached_id = cache.get(f"member_name:{nickname_normalized}")
        if cached_id and cached_id != member_id:
            return self.conflict(f"Nickname '{nickname_normalized}' đã tồn tại (cache)")

        # B2b: Kiểm tra trong DB
        existing_member = MemberModel.query.get(member_id)
        if not existing_member:
            return self.not_found(f"Không tìm thấy member với ID {member_id}")

        # B3: Kiểm tra dữ liệu
        if not validate_member_put(data):
            return self.bad_request("Lỗi dữ liệu không hợp lệ")

        # B4: Cập nhật DB
        existing_member.name = data.get("name", existing_member.name)
        existing_member.nickname = nickname_normalized
        existing_member.role = MemberRole(data.get("role", existing_member.role.value))
        existing_member.job = data.get("job", existing_member.job)
        if "team" in data:
            existing_member.team = MemberTeam(data["team"])
        db.session.commit()

        # B5: Xóa cache cũ
        cache.delete(f"member:{member_id}")
        cache.delete(f"member_name:{nickname_normalized}")

        # B6: Thêm cache mới
        cache.set(f"member:{member_id}", existing_member.to_dict())
        cache.set(f"member_name:{nickname_normalized}", member_id)

        return self.successful(data=existing_member.to_dict(), message="Cập nhật member thành công")



    def delete(self, member_id):
        # B1: Kiểm tra người dùng đã truyền member_id chưa, nếu chưa thì báo lỗi
        if not member_id:
            return self.bad_request("Lỗi không truyền ID")
        
        # B2a: Kiểm tra cache
        cached_member = cache.get(f"member:{member_id}")

        # B2b: Kiểm tra DB
        existing_member = MemberModel.query.get(member_id)
        if not existing_member:
            return self.not_found(f"Không tìm thấy member với ID {member_id}")

        # B3: Xóa DB
        db.session.delete(existing_member)
        db.session.commit()

        # B4: Xóa cache
        cache.delete(f"member:{member_id}")
        cache.delete(f"member_name:{normalize_nickname(existing_member.nickname)}")

        return self.successful(message="Xóa member thành công")



api.add_resource(MemberResource, "/members", "/members/<int:member_id>")