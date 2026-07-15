label prologue:
    # Note: Cảnh MC tỉnh dậy trên bãi biển và gặp Anna

    $ player_name = renpy.input("Nhập tên của bạn:", default="Robert")
    $ player_name = player_name.strip()

    if not player_name:
        $ player_name = "Robert"

    scene cg mc beach 1
    
    "Lạnh quá..."
    "Đầu mình đau như búa bổ. Chuyện quái gì vừa xảy ra vậy?"
    "Toàn thân ê ẩm, tay chân nặng trĩu. Mình thậm chí không nhớ nổi tại sao mình lại nằm đây..."

    scene cg mc beach 2
    "Toàn thân ê ẩm, tay chân nặng trĩu. Mình thậm chí không nhớ nổi tại sao mình lại nằm đây..."


    scene cg mc beach 3
    a "Trời ạ, Anh nghe thấy tôi nói không?"
    a "Anh gì ơi! Này! Anh còn thở không đấy?!"
    "Một giọng nữ trong trẻo nhưng đầy vẻ hốt hoảng vang lên ngay sát bên."
    "Hình bóng một cô gái trẻ mờ ảo hiện ra trước mắt..."

    label talk_anna_scene1:
        # Note: Hội thoại hỏi đáp với Anna về tình hình hiện tại
        scene cg anna meet 1
        p "Khụ... Nước... Đây là đâu vậy?"
        a "Trời đất, tạ ơn Chúa là anh tỉnh rồi! Anh đang ở bờ biển phía Nam. Sao anh lại trôi dạt vào tận đây thế này?"
        p "Trôi dạt? Tôi... tôi không biết nữa. Đầu tôi hoàn toàn trống rỗng."
        a "Được rồi, anh có thể tự đứng dậy chứ?"

    label talk_with_anna:
        # Note: Trò chuyện và nhờ Anna giúp tìm việc
        scene cg anna talk 1
        a "Anh không nhớ gì thật sao? Cả nhà cửa, gia đình hay bất cứ thứ gì?"
        p "Không... Một chút cũng không. Mọi thứ chỉ là một mảng sương mù."
        a "Thật tội nghiệp. Trên người anh cũng chẳng có giấy tờ gì cả. Lúc nãy tôi đi dạo dọc bờ biển thì thấy anh nằm bất tỉnh ở đây, làm tôi sợ chết khiếp."
        
        "Giọng cô ấy chùng xuống, có vẻ như thực sự lo lắng cho mình."
        "Tuy vẻ ngoài hơi ngốc nghếch và ngây thơ, nhưng cô gái này lại rất chu đáo."
        
        a "Này, anh có nhớ tên mình không đấy? Hay là quên luôn rồi?"
        p "Tên à... Hình như là... [player_name]. Đúng rồi, tôi là [player_name]."
        
        scene cg anna talk 2
        a "[player_name]... Tên nghe được đấy chứ! Tôi là Anna. Tôi làm thư ký cho Giám đốc điều hành khu resort ở ngay cạnh đây."
        
        a "Thôi, anh cứ nghỉ ngơi một chút cho lại sức nhé, tôi phải quay về làm việc đây. Sếp tôi mà biết tôi trốn việc đi dạo thì tiêu đời."
        p "Khoan đã, Anna!"
        "Nếu cô ấy đi mất, mình sẽ bơ vơ ở cái nơi xa lạ này. Mình không một đồng dính túi, không ký ức, không người thân."
        p "Cô... có thể giúp tôi tìm một công việc lặt vặt được không? Đổi lấy một chỗ ngủ qua đêm thôi cũng được."
        scene cg anna talk 1
        a "Công việc sao? Ừm... để xem nào..."
        a "À đúng rồi! Sếp Victoria của tôi đang điên đầu vì không tìm được người giám sát. Bà ấy khó tính lắm nên chẳng ai trụ nổi quá ba ngày."
        p "Người giám sát? Cụ thể là làm gì?"
        a "Anh sẽ phụ trách việc theo dõi và nhắc nhở nhân viên ở các khu vực. Mức lương hứa hẹn lắm đấy! Có điều..."
        $ mc_caring += 5
        $ anna_trust += 5
        $ renpy.notify("MC: +5 Ân cần | Anna: +5 Tin tưởng")
        
        scene cg anna talk 2

        a "Hihi, quyết định vậy nhé! Theo tôi về văn phòng để gặp Boss Victoria nào. Nhưng tôi cảnh báo trước, sếp của tôi không phải người dễ đối phó đâu."
        "Sếp của cô ấy ư? Nghe vẻ có chút gì đó đáng ngại..."
        
        scene cg anna walk 1
        a "Đi lối này! Anh vẫn tự đi được chứ?"
        p "Được, tôi đi theo cô đây."

        scene bg beach office day
        with fade

        show victoria profile at center
        with dissolve
        
        v "Vậy đây là người mới sao, Anna?"
        
        show anna profile at left
        with dissolve
        
        a "Vâng, sếp! Đây là người mà em đã đề cập."

        show maitha profile at right
        with dissolve
        
        m "Trông cũng khá đấy chứ."
        
        p "Ra đây là người quản lý tên Victoria mà Anna nhắc đến... Trông cô ấy toát ra một vẻ gì đó thật uy quyền."
        v "Được rồi, [player_name]. Tôi là Victoria, quản lý ở đây. Còn đây là Maitha."
        v "Chúng tôi cần hỏi cậu một vài câu để xem cậu có thực sự phù hợp với công việc này không."
        v "Cậu đã chuẩn bị sẵn sàng chưa?"

        $ tease_victoria_available = True

        label interview_loop:
        menu:
            "Trả lời tự tin":
                $ mc_intelligence += 5
                $ victoria_love += 5
                $ victoria_trust += 5
                $ renpy.notify("MC: +5 Thông minh | Victoria: +5 Thiện cảm, +5 Tin tưởng")
                p "Tất nhiên rồi, tôi luôn sẵn sàng cho mọi thử thách."
                v "Câu trả lời không tồi. Có vẻ cậu cũng có chút tự tin đấy."
                jump interview_continue

            "Trêu chọc Victoria" if tease_victoria_available:
                $ victoria_love -= 5
                $ renpy.notify("Victoria: -5 Thiện cảm")
                p "Sẵn sàng để đối phó với chị thì có."
                v "Cậu đang đùa với lửa đấy, nhóc."
                $ tease_victoria_available = False
                jump interview_loop

            "Nhìn trộm Maitha":
                $ maitha_love += 5
                $ victoria_trust -= 5
                $ renpy.notify("Maitha: +5 Thiện cảm | Victoria: -5 Tin tưởng")
                p "Hơi căng thẳng rồi đây... Thử lén nhìn người tên Maitha xem sao."
                m "Ồ, đang nhìn đi đâu vậy chàng trai?"
                v "Tôi đang hỏi cậu cơ mà. Tập trung vào đây đi!"
                jump interview_continue
                
        label interview_continue:
        v "Tuyệt lắm. Cậu được nhận. Từ ngày mai, cậu sẽ làm người giám sát ở đây."
        v "Nhớ làm việc cho đàng hoàng. Tôi không thích những kẻ lười biếng đâu."
        p "Chắc chắn rồi. Tôi sẽ không làm chị thất vọng."
        
        hide victoria profile
        hide maitha profile
        with dissolve
        
        show anna profile at center
        with move
        
        a "Chúc mừng anh! Giờ tôi sẽ dẫn anh đi tham quan một vòng nhé."
        p "Làm phiền cô rồi."
        
        scene bg resort day
        with fade
        
        a "Đây là khuôn viên chính của resort. Không khí ở đây rất tuyệt, phải không?"
        
        scene bg cafeteria day
        with fade
        
        a "Còn đây là nhà ăn. Chúng ta có những món hải sản ngon nhất vùng này đấy!"
        
        scene bg gym
        with fade
        
        a "Phòng Gym này thường có Maitha tập luyện. Nếu anh muốn rèn luyện sức khỏe thì cứ đến đây nhé."
        
        scene bg beach day
        with fade
        
        a "Và cuối cùng là bãi biển! Khu vực này cũng là nơi anh phải giám sát thường xuyên đấy."
        a "Hôm nay cứ nghỉ ngơi đi. Ngày mai chúng ta sẽ bắt đầu ngày làm việc đầu tiên."
        p "Cảm ơn cô, Anna."
        
        # Chuyển sang hệ thống map/thời gian
        jump start_day_loop
