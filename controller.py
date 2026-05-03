import pyautogui
import time

class Controller:
    prev_hand = None
    right_clicked = False
    left_clicked = False
    double_clicked = False
    dragging = False
    hand_Landmarks = None
    little_finger_down = None
    little_finger_up = None
    index_finger_down = None
    index_finger_up = None
    middle_finger_down = None
    middle_finger_up = None
    ring_finger_down = None
    ring_finger_up = None
    Thump_finger_down = None 
    Thump_finger_up = None
    all_fingers_down = None
    all_fingers_up = None
    index_finger_within_Thumb_finger = None
    middle_finger_within_Thumb_finger = None
    little_finger_within_Thumb_finger = None
    ring_finger_within_Thumb_finger = None
    screen_width, screen_height = pyautogui.size()

    # Cooldown tracking (taaki ek baar hi action ho)
    last_action_time = 0
    cooldown = 1.0  # seconds

    def update_fingers_status():
        Controller.little_finger_down = Controller.hand_Landmarks.landmark[20].y > Controller.hand_Landmarks.landmark[17].y
        Controller.little_finger_up = Controller.hand_Landmarks.landmark[20].y < Controller.hand_Landmarks.landmark[17].y
        Controller.index_finger_down = Controller.hand_Landmarks.landmark[8].y > Controller.hand_Landmarks.landmark[5].y
        Controller.index_finger_up = Controller.hand_Landmarks.landmark[8].y < Controller.hand_Landmarks.landmark[5].y
        Controller.middle_finger_down = Controller.hand_Landmarks.landmark[12].y > Controller.hand_Landmarks.landmark[9].y
        Controller.middle_finger_up = Controller.hand_Landmarks.landmark[12].y < Controller.hand_Landmarks.landmark[9].y
        Controller.ring_finger_down = Controller.hand_Landmarks.landmark[16].y > Controller.hand_Landmarks.landmark[13].y
        Controller.ring_finger_up = Controller.hand_Landmarks.landmark[16].y < Controller.hand_Landmarks.landmark[13].y
        Controller.Thump_finger_down = Controller.hand_Landmarks.landmark[4].y > Controller.hand_Landmarks.landmark[13].y
        Controller.Thump_finger_up = Controller.hand_Landmarks.landmark[4].y < Controller.hand_Landmarks.landmark[13].y
        Controller.all_fingers_down = Controller.index_finger_down and Controller.middle_finger_down and Controller.ring_finger_down and Controller.little_finger_down
        Controller.all_fingers_up = Controller.index_finger_up and Controller.middle_finger_up and Controller.ring_finger_up and Controller.little_finger_up
        Controller.index_finger_within_Thumb_finger = Controller.hand_Landmarks.landmark[8].y > Controller.hand_Landmarks.landmark[4].y and Controller.hand_Landmarks.landmark[8].y < Controller.hand_Landmarks.landmark[2].y
        Controller.middle_finger_within_Thumb_finger = Controller.hand_Landmarks.landmark[12].y > Controller.hand_Landmarks.landmark[4].y and Controller.hand_Landmarks.landmark[12].y < Controller.hand_Landmarks.landmark[2].y
        Controller.little_finger_within_Thumb_finger = Controller.hand_Landmarks.landmark[20].y > Controller.hand_Landmarks.landmark[4].y and Controller.hand_Landmarks.landmark[20].y < Controller.hand_Landmarks.landmark[2].y
        Controller.ring_finger_within_Thumb_finger = Controller.hand_Landmarks.landmark[16].y > Controller.hand_Landmarks.landmark[4].y and Controller.hand_Landmarks.landmark[16].y < Controller.hand_Landmarks.landmark[2].y

    def is_cooldown_over():
        return (time.time() - Controller.last_action_time) > Controller.cooldown

    def update_action_time():
        Controller.last_action_time = time.time()

    def get_position(hand_x_position, hand_y_position):
        old_x, old_y = pyautogui.position()
        current_x = int(hand_x_position * Controller.screen_width)
        current_y = int(hand_y_position * Controller.screen_height)

        ratio = 1
        Controller.prev_hand = (current_x, current_y) if Controller.prev_hand is None else Controller.prev_hand
        delta_x = current_x - Controller.prev_hand[0]
        delta_y = current_y - Controller.prev_hand[1]
        
        Controller.prev_hand = [current_x, current_y]
        current_x , current_y = old_x + delta_x * ratio , old_y + delta_y * ratio

        threshold = 5
        if current_x < threshold:
            current_x = threshold
        elif current_x > Controller.screen_width - threshold:
            current_x = Controller.screen_width - threshold
        if current_y < threshold:
            current_y = threshold
        elif current_y > Controller.screen_height - threshold:
            current_y = Controller.screen_height - threshold

        return (current_x, current_y)
        
    def cursor_moving():
        point = 9
        current_x, current_y = Controller.hand_Landmarks.landmark[point].x, Controller.hand_Landmarks.landmark[point].y
        x, y = Controller.get_position(current_x, current_y)
        cursor_freezed = Controller.all_fingers_up and Controller.Thump_finger_down
        if not cursor_freezed:
            pyautogui.moveTo(x, y, duration=0)
    
    def detect_scrolling():
        scrolling_up = Controller.little_finger_up and Controller.index_finger_down and Controller.middle_finger_down and Controller.ring_finger_down
        if scrolling_up:
            pyautogui.scroll(120)
            print("Scrolling UP")

        scrolling_down = Controller.index_finger_up and Controller.middle_finger_down and Controller.ring_finger_down and Controller.little_finger_down
        if scrolling_down:
            pyautogui.scroll(-120)
            print("Scrolling DOWN")

    def detect_zoomming():
        zoomming = Controller.index_finger_up and Controller.middle_finger_up and Controller.ring_finger_down and Controller.little_finger_down
        window = .05
        index_touches_middle = abs(Controller.hand_Landmarks.landmark[8].x - Controller.hand_Landmarks.landmark[12].x) <= window
        zoomming_out = zoomming and index_touches_middle
        zoomming_in = zoomming and not index_touches_middle
        
        if zoomming_out:
            pyautogui.keyDown('ctrl')
            pyautogui.scroll(-50)
            pyautogui.keyUp('ctrl')
            print("Zooming Out")

        if zoomming_in:
            pyautogui.keyDown('ctrl')
            pyautogui.scroll(50)
            pyautogui.keyUp('ctrl')
            print("Zooming In")

    def detect_clicking():
        left_click_condition = Controller.index_finger_within_Thumb_finger and Controller.middle_finger_up and Controller.ring_finger_up and Controller.little_finger_up and not Controller.middle_finger_within_Thumb_finger and not Controller.ring_finger_within_Thumb_finger and not Controller.little_finger_within_Thumb_finger
        if not Controller.left_clicked and left_click_condition:
            pyautogui.click()
            Controller.left_clicked = True
            print("Left Clicking")
        elif not Controller.index_finger_within_Thumb_finger:
            Controller.left_clicked = False

        right_click_condition = Controller.middle_finger_within_Thumb_finger and Controller.index_finger_up and Controller.ring_finger_up and Controller.little_finger_up and not Controller.index_finger_within_Thumb_finger and not Controller.ring_finger_within_Thumb_finger and not Controller.little_finger_within_Thumb_finger
        if not Controller.right_clicked and right_click_condition:
            pyautogui.rightClick()
            Controller.right_clicked = True
            print("Right Clicking")
        elif not Controller.middle_finger_within_Thumb_finger:
            Controller.right_clicked = False

        double_click_condition = Controller.ring_finger_within_Thumb_finger and Controller.index_finger_up and Controller.middle_finger_up and Controller.little_finger_up and not Controller.index_finger_within_Thumb_finger and not Controller.middle_finger_within_Thumb_finger and not Controller.little_finger_within_Thumb_finger
        if not Controller.double_clicked and double_click_condition:
            pyautogui.doubleClick()
            Controller.double_clicked = True
            print("Double Clicking")
        elif not Controller.ring_finger_within_Thumb_finger:
            Controller.double_clicked = False
    
    def detect_dragging():
        if not Controller.dragging and Controller.all_fingers_down:
            pyautogui.mouseDown(button="left")
            Controller.dragging = True
            print("Dragging")
        elif not Controller.all_fingers_down:
            pyautogui.mouseUp(button="left")
            Controller.dragging = False

    # ===================== NAE FEATURES =====================

    def detect_volume():
        """
        Volume Up  -> Sirf Little finger UP, baaki sab DOWN
        Volume Down-> Sirf Little finger DOWN, Index UP, baaki DOWN
        """
        if not Controller.is_cooldown_over():
            return

        volume_up = (Controller.little_finger_up and
                     Controller.index_finger_down and
                     Controller.middle_finger_down and
                     Controller.ring_finger_down and
                     Controller.Thump_finger_down)

        volume_down = (Controller.little_finger_down and
                       Controller.index_finger_up and
                       Controller.middle_finger_down and
                       Controller.ring_finger_down and
                       Controller.Thump_finger_down)

        if volume_up:
            pyautogui.press('volumeup')
            Controller.update_action_time()
            print("Volume UP 🔊")

        elif volume_down:
            pyautogui.press('volumedown')
            Controller.update_action_time()
            print("Volume DOWN 🔉")

    def detect_mute():
        """
        Mute/Unmute -> All fingers DOWN + Thumb UP
        """
        if not Controller.is_cooldown_over():
            return

        mute_condition = (Controller.all_fingers_down and
                          Controller.Thump_finger_up)

        if mute_condition:
            pyautogui.press('volumemute')
            Controller.update_action_time()
            print("Mute/Unmute 🔇")

    def detect_alt_tab():
        """
        Alt+Tab (Window Switch) -> Thumb UP + Index UP, baaki sab DOWN
        """
        if not Controller.is_cooldown_over():
            return

        alt_tab_condition = (Controller.Thump_finger_up and
                             Controller.index_finger_up and
                             Controller.middle_finger_down and
                             Controller.ring_finger_down and
                             Controller.little_finger_down)

        if alt_tab_condition:
            pyautogui.hotkey('alt', 'tab')
            Controller.update_action_time()
            print("Alt+Tab 🔄")

    def detect_screenshot():
        """
        Screenshot -> All fingers UP + Thumb UP (sab upar)
        """
        if not Controller.is_cooldown_over():
            return

        screenshot_condition = (Controller.all_fingers_up and
                                Controller.Thump_finger_up)

        if screenshot_condition:
            pyautogui.hotkey('win', 'shift', 's')
            Controller.update_action_time()
            print("Screenshot 📸")

    def detect_copy_paste_undo():
        """
        Copy  -> Thumb touches Ring finger (ring_finger_within_Thumb)
        Paste -> Thumb touches Little finger (little_finger_within_Thumb)
        Undo  -> Thumb touches Middle finger (middle_finger_within_Thumb)
        """
        if not Controller.is_cooldown_over():
            return

        # Copy - Ctrl+C
        copy_condition = (Controller.ring_finger_within_Thumb_finger and
                          Controller.index_finger_up and
                          Controller.middle_finger_up and
                          Controller.little_finger_up and
                          not Controller.index_finger_within_Thumb_finger and
                          not Controller.middle_finger_within_Thumb_finger and
                          not Controller.little_finger_within_Thumb_finger)

        # Paste - Ctrl+V
        paste_condition = (Controller.little_finger_within_Thumb_finger and
                           Controller.index_finger_up and
                           Controller.middle_finger_up and
                           Controller.ring_finger_up and
                           not Controller.index_finger_within_Thumb_finger and
                           not Controller.middle_finger_within_Thumb_finger and
                           not Controller.ring_finger_within_Thumb_finger)

        # Undo - Ctrl+Z
        undo_condition = (Controller.middle_finger_within_Thumb_finger and
                          Controller.index_finger_up and
                          Controller.ring_finger_up and
                          Controller.little_finger_up and
                          not Controller.index_finger_within_Thumb_finger and
                          not Controller.ring_finger_within_Thumb_finger and
                          not Controller.little_finger_within_Thumb_finger)

        if copy_condition:
            pyautogui.hotkey('ctrl', 'c')
            Controller.update_action_time()
            print("Copy 📋")

        elif paste_condition:
            pyautogui.hotkey('ctrl', 'v')
            Controller.update_action_time()
            print("Paste 📌")

        elif undo_condition:
            pyautogui.hotkey('ctrl', 'z')
            Controller.update_action_time()
            print("Undo ↩️")

    def detect_window_controls():
        """
        Show Desktop (Win+D)  -> Ring + Little UP, Index + Middle DOWN
        New Tab (Ctrl+T)      -> Index + Little UP, Middle + Ring DOWN
        Close Tab (Ctrl+W)    -> Middle + Little UP, Index + Ring DOWN
        Refresh (Ctrl+R)      -> Only Ring UP, baaki DOWN
        Play/Pause (Space)    -> Only Index UP, baaki DOWN
        """
        if not Controller.is_cooldown_over():
            return

        # Win+D - Show Desktop
        show_desktop = (Controller.ring_finger_up and
                        Controller.little_finger_up and
                        Controller.index_finger_down and
                        Controller.middle_finger_down and
                        Controller.Thump_finger_down)

        # Ctrl+T - New Tab
        new_tab = (Controller.index_finger_up and
                   Controller.little_finger_up and
                   Controller.middle_finger_down and
                   Controller.ring_finger_down and
                   Controller.Thump_finger_down)

        # Ctrl+W - Close Tab
        close_tab = (Controller.middle_finger_up and
                     Controller.little_finger_up and
                     Controller.index_finger_down and
                     Controller.ring_finger_down and
                     Controller.Thump_finger_down)

        # Ctrl+R - Refresh
        refresh = (Controller.ring_finger_up and
                   Controller.index_finger_down and
                   Controller.middle_finger_down and
                   Controller.little_finger_down and
                   Controller.Thump_finger_down)

        # Space - Play/Pause
        play_pause = (Controller.index_finger_up and
                      Controller.middle_finger_down and
                      Controller.ring_finger_down and
                      Controller.little_finger_down and
                      Controller.Thump_finger_down)

        if show_desktop:
            pyautogui.hotkey('win', 'd')
            Controller.update_action_time()
            print("Show Desktop 🖥️")

        elif new_tab:
            pyautogui.hotkey('ctrl', 't')
            Controller.update_action_time()
            print("New Tab 📑")

        elif close_tab:
            pyautogui.hotkey('ctrl', 'w')
            Controller.update_action_time()
            print("Close Tab ❌")

        elif refresh:
            pyautogui.hotkey('ctrl', 'r')
            Controller.update_action_time()
            print("Refresh 🔃")

        elif play_pause:
            pyautogui.press('space')
            Controller.update_action_time()
            print("Play/Pause ⏯️")