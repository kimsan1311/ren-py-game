# Game Design Document (GDD)
*Bản thảo Thiết kế Game Visual Novel*

## 1. Bối Cảnh & Cốt Truyện (Setting & Plot)
- **Bối cảnh chính:** Một thành phố biển sầm uất, xinh đẹp và tràn đầy sức sống.
- **Mở đầu câu chuyện:** Nhân vật chính (MC) tỉnh dậy sau khi bị trôi dạt vào thành phố biển này và nhận ra mình đã hoàn toàn mất trí nhớ. Tại đây, anh tình cờ gặp Anna - cô thư ký của Giám đốc thành phố. Nhờ lòng tốt của Anna, MC được giới thiệu vào làm công việc tạp vụ/lau dọn tại **Beach Office** - trụ sở điều hành các hoạt động kinh doanh ở bãi biển.

---

## 2. Tuyến Nhân Vật (Characters)

### 2.1. Nhân vật chính (MC)
- **Tình trạng:** Mất trí nhớ, làm tạp vụ tại Beach Office.
- **Khả năng đặc biệt:** Sở hữu một "Hệ thống chinh phục" trong tâm trí.
- **Phát triển:** Có thể học được các "Kỹ năng đặc biệt" thông qua việc hoàn thành các nhiệm vụ phụ (Side Quests) rải rác trong khu vực bãi biển.

### 2.2. Các nhân vật nữ chính (Heroines)

**🎀 Anna (24 tuổi) - Thư ký Giám đốc**
- **Ngoại hình:** Xinh đẹp, quyến rũ và mang năng lượng trẻ trung.
- **Tính cách bề ngoài:** Hơi ngốc nghếch (ditzy), đáng yêu.
- **Nội tại (Bản chất):** Một cô gái vô cùng chu đáo và luôn quan tâm đến người khác. Trái với vẻ ngoài, trong công việc cô là người cực kỳ nhanh nhạy và thông minh. Tuy nhiên, trong chuyện tình cảm thì cô khá thụ động.
- **Chỉ số MC cần tập trung để chinh phục:** **Ân cần**

**👑 Victoria (28 tuổi) - Giám đốc Beach Office**
- **Vai trò:** Điều hành toàn bộ mảng kinh doanh tại bãi biển.
- **Ngoại hình:** Một người phụ nữ trưởng thành, xinh đẹp, toát lên vẻ thành công từ sớm.
- **Tính cách bề ngoài:** Kiêu ngạo, lạnh lùng, có xu hướng S (Sadistic). Cô xem thường tất cả mọi người, ngoại trừ Anna (thư ký) và Maitha (bạn thân).
- **Nội tại (Bản chất):** Thực chất cô là một người đam mê kiểm soát (control freak). Thái độ xem thường và kiêu ngạo chỉ là lớp vỏ bọc, một cơ chế phòng vệ để cô giữ khoảng cách an toàn với mọi người xung quanh.
- **Chỉ số MC cần tập trung để chinh phục:** **Thông minh**

**💪 Maitha - Personal Trainer (PT)**
- **Vai trò:** Bạn thân của Victoria, được Victoria đặc biệt mời đến làm PT cá nhân để lo liệu sức khỏe và chế độ dinh dưỡng.
- **Nội tại (Bản chất):** Một người phụ nữ vô cùng mạnh mẽ, quyến rũ. Trái ngược với Anna, Maitha có tính chủ động cực kỳ cao, suy nghĩ phóng khoáng và cởi mở.
- **Chỉ số MC cần tập trung để chinh phục:** **Sức mạnh**

### 2.3. Các nhân vật phụ (NPCs)
- **Sophia:** Nhân viên làm việc tại Cafeteria ở Bãi tắm. Cô có tính cách dịu dàng, ân cần và kỹ năng phục vụ khách hàng tuyệt vời.
- Các nhân viên khác tại chuỗi cửa hàng bãi biển.
- Khách du lịch vãng lai đến chơi ở bãi biển.

---

## 3. Cơ Chế Gameplay (Core Mechanics)

### 3.1. Hệ thống Chinh Phục (Conquest System)
Hệ thống bí ẩn trong tâm trí MC đóng vai trò như một người "cố vấn chiến lược":
- **Giải đố & Thu thập thông tin:** MC cần đi xung quanh các khu vực, nói chuyện hoặc giải đố để thu thập dữ liệu về các nữ chính.
- **Tổng hợp & Kết luận:** Dựa trên những thông tin thu thập được, Hệ thống sẽ tổng hợp tính cách, sở thích của từng cô gái và **đề xuất các hành động/lựa chọn hội thoại đúng đắn nhất** để MC sử dụng trong các tình huống quan trọng.

### 3.2. Hệ thống Chỉ số (Stats System)

**📌 Thông số của nhân vật chính (MC):**
- **Ân cần (Caring):** Tăng khả năng tiếp cận và thấu hiểu Anna.
- **Thông minh (Intelligence):** Dùng để đối phó và phá vỡ lớp phòng vệ của Victoria.
- **Sức mạnh (Strength):** Gây ấn tượng và thu hút sự chú ý của Maitha.
- **Thể lực (Stamina):** Dùng để thực hiện các hành động trong ngày (làm việc, tập luyện, tìm kiếm). Chỉ số này sẽ **reset (hồi phục) mỗi ngày**.

**📌 Thông số của các Nữ chính (Heroines):**
Mỗi cô gái sẽ có thanh trạng thái riêng đối với MC:
1. **Độ hiểu biết về nhân vật:** MC càng hiểu rõ, Hệ thống càng tư vấn chính xác.
2. **Độ thiện cảm:** Quyết định thái độ của họ với MC.
3. **Độ tin tưởng:** Quyết định việc họ có chia sẻ bí mật hay giao nhiệm vụ quan trọng cho MC hay không.
4. **Trạng thái Mối quan hệ:** Xa lạ ➔ Người quen ➔ Bạn bè ➔ Tình yêu ➔ Harem.
*(Lưu ý: Khi chỉ số của MC và thông số của Heroine đạt đến các mốc cụ thể, sẽ tự động kích hoạt các Event / CG đặc biệt).*

---

## 4. Các Khu Vực Trong Game (Map Locations)

1. **Bãi Tắm (The Beach):** Khu vực trung tâm nhộn nhịp, bờ biển tuyệt đẹp với rất đông du khách. Tại đây có một **Cafeteria** (Nơi Sophia làm việc).
2. **Cụm Khách Sạn & Ăn Chơi:** Lối đi bộ sầm uất trải dài dọc từ Bãi Tắm đến Beach Office. Bao gồm các cửa hàng kinh doanh, mua sắm và các **Beach Club** hoạt động mạnh về đêm.
3. **Beach Office:** Trụ sở làm việc chính của Giám đốc Victoria, PT Maitha, Thư ký Anna và cũng là nơi MC làm công việc lau dọn.
4. **Phòng Gym:** Khu vực dành riêng cho việc rèn luyện thể chất, là địa bàn hoạt động chính của Maitha và Victoria.
