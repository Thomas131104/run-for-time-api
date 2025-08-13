from flask_restful import Resource

class InterfaceResource(Resource):
    """
    Lớp cơ sở cho các tài nguyên API, cung cấp các phương thức chuẩn hóa
    đầu ra và phản hồi HTTP thông dụng.

    Mọi phản hồi đều tuân theo định dạng:
    {
        "status_code": int,
        "message": str,
        "data": Any | None,
        "error": Any | None
    }
    """



    @staticmethod
    def result(status_code: int, message: str = None, data=None, error=None) -> dict:
        """
        Chuẩn hóa đầu ra của API.

        Args:
            status_code (int): Mã trạng thái HTTP.
            message (str): Thông điệp mô tả kết quả.
            data (Any, optional): Dữ liệu trả về. Mặc định là None.
            error (Any, optional): Thông tin lỗi nếu có. Mặc định là None.

        Returns:
            dict: Kết quả phản hồi chuẩn hóa.
        """
        return {
            "status_code": status_code,
            "message": message,
            "data": data,
            "error": error
        }



    # ========== Thành công ==========
    def successful(self, data=None, message="Successful") -> dict:
        """Phản hồi khi xử lý thành công (HTTP 200)."""
        return self.result(200, message, data=data)

    def created(self, data=None, message="Created") -> dict:
        """Phản hồi khi tạo mới tài nguyên thành công (HTTP 201)."""
        return self.result(201, message, data=data)
    
    def no_content(self, message = "No Content") -> dict:
        """Phản hồi khi thao tác thành công mà không trả về gì (HTTP 204)"""
        return self.result(204, message)



    # ========== Lỗi phổ biến ==========
    def bad_request(self, error="Bad request") -> dict:
        """Phản hồi khi yêu cầu không hợp lệ (HTTP 400)."""
        return self.result(400, "Bad Request", error=error)

    def unauthorized(self, error="Unauthorized") -> dict:
        """Phản hồi khi chưa xác thực (HTTP 401)."""
        return self.result(401, "Unauthorized", error=error)

    def forbidden(self, error="Forbidden") -> dict:
        """Phản hồi khi bị từ chối quyền truy cập (HTTP 403)."""
        return self.result(403, "Forbidden", error=error)

    def not_found(self, error="Not Found") -> dict:
        """Phản hồi khi không tìm thấy tài nguyên (HTTP 404)."""
        return self.result(404, "Not Found", error=error)

    def conflict(self, error="Conflict") -> dict:
        """Phản hồi khi có xung đột dữ liệu (HTTP 409)."""
        return self.result(409, "Conflict", error=error)

    def internal_error(self, error="Internal Server Error") -> dict:
        """Phản hồi khi xảy ra lỗi máy chủ (HTTP 500)."""
        return self.result(500, "Internal Server Error", error=error)

    def unimplement(self, error = "Unimplement") -> dict:
        """Phản hồi khi phương thức chưa được triển khai (HTTP 501)."""
        return self.result(501, "Unimplement", error=error)

    def unreachable(self, error="Endpoint không thể truy cập"):
        """Trả về lỗi khi endpoint không khả dụng"""
        return self.result(403, "Unreachable", error=error)



    # ========== HTTP methods ==========
    def get(self):
        """Xử lý yêu cầu GET (chưa triển khai)."""
        return self.unimplement()

    def post(self):
        """Xử lý yêu cầu POST (chưa triển khai)."""
        return self.unimplement()

    def put(self):
        """Xử lý yêu cầu PUT (chưa triển khai)."""
        return self.unimplement()

    def patch(self):
        """Xử lý yêu cầu PATCH (chưa triển khai)."""
        return self.unimplement()

    def delete(self):
        """Xử lý yêu cầu DELETE (chưa triển khai)."""
        return self.unimplement()
