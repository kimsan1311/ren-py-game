# ==============================================================================
# HỆ THỐNG CHỈ SỐ MỸ NHÂN VÀ HỆ THỐNG (SYSTEM & CHARACTER STATS)
# ==============================================================================

init python:
    class GirlProfile(object):
        def __init__(self, id_name, name, role, tags, desc, love_var, sub_var, sub_label, hint_reqs=None, hint_text="", req_text=""):
            self.id_name = id_name
            self.name = name
            self.role = role
            self.tags = tags # Các từ khóa tính cách cốt lõi
            self.desc = desc # Mô tả nhân vật
            self.love_var = love_var # Tên biến thiện cảm (string)
            self.sub_var = sub_var # Tên biến chỉ số phụ (string)
            self.sub_label = sub_label # Nhãn hiển thị của chỉ số phụ
            self.hint_reqs = hint_reqs if hint_reqs else [] # Danh sách điều kiện, vd: [("mc_intelligence", 10)]
            self.hint_text = hint_text # Hiện ra khi đủ điều kiện
            self.req_text = req_text # Hiện ra khi chưa đủ điều kiện

        def check_hint_reqs(self):
            for var_name, req_val in self.hint_reqs:
                if getattr(store, var_name, 0) < req_val:
                    return False
            return True

    # Khởi tạo danh sách hồ sơ nhân vật
    girls_list = [
        GirlProfile(
            id_name="anna",
            name="Anna",
            role="Thư ký",
            tags=["Xinh đẹp", "Ngốc nghếch", "Nghe lời"],
            desc="Thư ký của Giám đốc điều hành khu du lịch biển. Một cô gái vô cùng quyến rũ, nóng bỏng nhưng đầu óc lại hơi ngốc nghếch, ngây thơ và cực kỳ nghe lời cấp trên.",
            love_var="anna_love",
            sub_var="anna_trust",
            sub_label="Độ tin tưởng",
            hint_reqs=[("mc_caring", 10)],
            hint_text="Anna đang đi dạo ở khu Resort vào buổi Sáng.",
            req_text="Yêu cầu: 10 Ân cần."
        ),
        GirlProfile(
            id_name="victoria",
            name="Victoria",
            role="Boss / Giám đốc",
            tags=["Khó tính", "Trong nóng ngoài lạnh", "Cay nghiệt"],
            desc="Giám đốc điều hành khó tính của resort. Bên ngoài luôn tỏ ra nghiêm khắc, lạnh lùng và thích nói những lời cay nghiệt, nhưng thực chất là người trong nóng ngoài lạnh.",
            love_var="victoria_love",
            sub_var="victoria_trust",
            sub_label="Độ tin tưởng",
            hint_reqs=[("mc_intelligence", 15)],
            hint_text="Đến gặp Victoria tại Bãi biển vào buổi Chiều.",
            req_text="Yêu cầu: 15 Thông minh."
        ),
        GirlProfile(
            id_name="maitha",
            name="Maitha",
            role="Gymer",
            tags=["Mạnh mẽ", "Yêu thể thao", "Vô tư"],
            desc="Một cô nàng đam mê thể hình với vóc dáng săn chắc, khỏe khoắn. Tính tình mạnh mẽ, thẳng thắn, tràn đầy tinh thần thể thao và cực kỳ vô tư, phóng khoáng.",
            love_var="maitha_love",
            sub_var="maitha_trust",
            sub_label="Độ tin tưởng",
            hint_reqs=[("mc_strength", 10)],
            hint_text="Maitha đang tập luyện tại phòng Gym.",
            req_text="Yêu cầu: 10 Sức mạnh."
        )
    ]

# Biến lưu trạng thái hiển thị gợi ý
default show_hints_dict = {"anna": False, "victoria": False, "maitha": False}

# ==============================================================================
# GIAO DIỆN HIỂN THỊ CHỈ SỐ (STATS GUI)
# ==============================================================================

screen girl_stats():
    modal True
    tag menu
    
    # Nền mờ kính tối (Glassmorphic style backdrop)
    add Solid("#0b0d19f0")
    
    # Đóng bằng phím Esc hoặc nút nhấp chuột phải
    key "game_menu" action Hide("girl_stats")
    
    frame:
        background Solid("#121629d0")
        xalign 0.5
        yalign 0.5
        xsize 1700
        ysize 950
        padding (40, 30)
        
        vbox:
            xfill True
            spacing 25
            
            # Header
            hbox:
                xfill True
                text "HỆ THỐNG CHỈ SỐ" size 40 color "#ff7675" bold True yalign 0.5
                textbutton "ĐÓNG (X)" action Hide("girl_stats") xalign 1.0 yalign 0.5:
                    text_size 20
                    text_color "#9ca3af"
                    text_hover_color "#ff7675"
                    background None
            
            # --- PHẦN 1: CHỈ SỐ MC ---
            frame:
                background Solid("#1d223d")
                xfill True
                ysize 150
                padding (20, 20)
                
                vbox:
                    spacing 10
                    text "Thông Tin Nhân Vật Chính ([player_name])" size 26 color "#74b9ff" bold True
                    
                    hbox:
                        spacing 50
                        xfill True
                        
                        vbox:
                            text "Thông Minh" size 20 color "#dfe4ea"
                            text "[mc_intelligence]" size 28 color "#0984e3" bold True
                        vbox:
                            text "Ân Cần" size 20 color "#dfe4ea"
                            text "[mc_caring]" size 28 color "#00cec9" bold True
                        vbox:
                            text "Sức Mạnh" size 20 color "#dfe4ea"
                            text "[mc_strength]" size 28 color "#d63031" bold True
                        vbox:
                            text "Thể Lực" size 20 color "#dfe4ea"
                            text "[mc_stamina]" size 28 color "#e84393" bold True

            # --- PHẦN 2: CHỈ SỐ CÁC CÔ GÁI ---
            hbox:
                spacing 30
                xalign 0.5
                
                for girl in girls_list:
                    $ love_val = getattr(store, girl.love_var, 0)
                    $ sub_val = getattr(store, girl.sub_var, 0)
                    
                    frame:
                        background Solid("#1d223d")
                        xsize 510
                        ysize 600
                        padding (20, 20)
                        
                        vbox:
                            spacing 15
                            xfill True
                            
                            # Tên & Vai trò
                            vbox:
                                spacing 2
                                text girl.name size 32 color "#ffffff" bold True xalign 0.5
                                text girl.role size 18 color "#74b9ff" italic True xalign 0.5
                            
                            # Tags tính cách
                            hbox:
                                spacing 8
                                xalign 0.5
                                for tag in girl.tags:
                                    frame:
                                        background Solid("#2d355a")
                                        padding (10, 5)
                                        text tag size 14 color "#dfe4ea"
                            
                            # Mô tả nhân vật (Description)
                            frame:
                                background Solid("#0e112080")
                                padding (15, 15)
                                xfill True
                                ysize 180
                                text girl.desc size 16 color "#d1d5db" line_spacing 4 justify True
                            
                            # Các thanh chỉ số
                            vbox:
                                spacing 16
                                xfill True
                                
                                # Chỉ số 1: Thiện cảm
                                vbox:
                                    spacing 5
                                    hbox:
                                        xfill True
                                        text "♥ Thiện Cảm" size 16 color "#ff7675" bold True
                                        text ("[love_val]%") size 16 color "#ff7675" xalign 1.0
                                    bar value love_val range 100 ysize 15 left_bar Solid("#ff7675") right_bar Solid("#2d3436") thumb None
                                
                                # Chỉ số 2: Đặc biệt
                                vbox:
                                    spacing 5
                                    hbox:
                                        xfill True
                                        text girl.sub_label size 16 color "#2ed573" bold True
                                        text ("[sub_val]%") size 16 color "#2ed573" xalign 1.0
                                    bar value sub_val range 100 ysize 15 left_bar Solid("#2ed573") right_bar Solid("#2d3436") thumb None
                                    
                            null height 10
                            
                            # Hệ thống gợi ý
                            textbutton "Xem Gợi Ý":
                                xalign 0.5
                                text_size 20
                                text_color "#fdcb6e"
                                text_hover_color "#ffeaa7"
                                action ToggleDict(show_hints_dict, girl.id_name)
                                
                            if show_hints_dict[girl.id_name]:
                                frame:
                                    background Solid("#00000080")
                                    padding (10, 10)
                                    xfill True
                                    if girl.check_hint_reqs():
                                        text girl.hint_text size 16 color "#55efc4" justify True text_align 0.5 xalign 0.5
                                    else:
                                        text girl.req_text size 16 color "#ff7675" justify True text_align 0.5 xalign 0.5

# ==============================================================================
# NÚT BẤM FLOATING ĐỂ MỞ BẢNG CHỈ SỐ
# ==============================================================================

screen stats_toggle_button():
    zorder 90
    if quick_menu and not renpy.get_screen('choice') and not renpy.get_screen('girl_stats'):
        frame:
            background Solid("#161a30c0")
            align (0.98, 0.02)
            padding (12, 8)
            textbutton "Hệ Thống ♥" action Show("girl_stats"):
                text_size 18
                text_color "#ff7675"
                text_hover_color "#ff4757"
                text_bold True
                background None

# Tự động hiển thị nút bấm này trên màn hình chơi game
init python:
    config.overlay_screens.append("stats_toggle_button")
