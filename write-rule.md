# Quy tắc Viết Kịch Bản (Visual Novel)

Khi tiến hành viết hoặc hỗ trợ viết kịch bản cho dự án game này, hãy tuân thủ nghiêm ngặt các quy tắc sau:

- **Rule 1 - Góc nhìn thứ nhất:** Câu chuyện phải luôn được kể bằng góc nhìn của nhân vật chính.
- **Rule 2 - Lược bỏ mô tả hành động:** Chỉ tập trung vào các đoạn hội thoại (dialogue) và độc thoại nội tâm của nhân vật. Tuyệt đối không được viết câu chữ để mô tả hành động (vd: *Tôi mở cửa bước vào*), vì các hành động và ngữ cảnh này sẽ được thể hiện hoàn toàn bằng hình ảnh hiển thị trong game (CG, Sprite, Background).
- **Rule 3 - Văn phong tự nhiên:** Hạn chế lặp từ, sử dụng ngôn ngữ tự nhiên, cảm xúc và chân thực như văn nói đời thường.
- **Rule 4 - Không mô tả cảnh vật:** Tuyệt đối không dùng câu chữ để miêu tả cảnh vật xung quanh (không gian, thời tiết, ánh sáng, âm thanh, mùi vị môi trường). Tất cả những yếu tố này sẽ được xử lý bằng Background (hình nền) và Audio (âm thanh) trong game.
- **Rule 5 - Tự động đặt tên ảnh (Placeholder CGs):** Nếu kịch bản yêu cầu hiển thị biểu cảm hoặc hành động mới mà chưa có sẵn hình ảnh (CG), hãy chủ động đặt một tên file phù hợp theo chuẩn và gọi nó trong script (vd: `scene cg anna smile 1`), tôi sẽ tạo và bổ sung ảnh sau. Lưu ý: File CG (câu lệnh `scene`) bắt buộc phải thay đổi tương ứng mỗi khi biểu cảm hoặc hành động của nhân vật thay đổi trong lúc trò chuyện.
