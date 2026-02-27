#This is the main game file for Fnaf10
import pyxel

#Game Settings--------------------------
is_keyboard = True
#End Game Settings---------------------

# Screen sizes
TOP_SCREEN_WIDTH = 400
TOP_SCREEN_HEIGHT = 240
BOTTOM_SCREEN_WIDTH = 320
BOTTOM_SCREEN_HEIGHT = 240
WINDOW_WIDTH = max(TOP_SCREEN_WIDTH, BOTTOM_SCREEN_WIDTH)
WINDOW_HEIGHT = TOP_SCREEN_HEIGHT + BOTTOM_SCREEN_HEIGHT
BOTTOM_X_OFFSET = (WINDOW_WIDTH - BOTTOM_SCREEN_WIDTH) // 2


#Game State:
STATE_LOADING = 0
STATE_MENU = 1
STATE_GAME = 2
NIGHT = 1

class App:
    def __init__(self):
        
        pyxel.init(WINDOW_WIDTH, WINDOW_HEIGHT)
        pyxel.load("my_resource.pyxres")
        self.player_x = 0
        self.player_y = 60
        self.state = STATE_LOADING
        self.loading_timer = 0
        self.menu_index = 0 #either 0 for start new game or 1 for continue game.
        self.on_foot = False
        self.face_right = True


        pyxel.run(self.update, self.draw)

    def update(self):
        #loading stuff
        if self.state == STATE_LOADING:
            self.loading_timer += 1
            if self.loading_timer > 120:  # 2 seconds at 60 FPS
                self.state = STATE_MENU
                self.loading_timer = 0
            return
            
        #MENU
        if self.state == STATE_MENU:
            if(is_keyboard):
                if pyxel.btnp(pyxel.KEY_W):
                    self.menu_index = (self.menu_index - 1) % 2
                if pyxel.btnp(pyxel.KEY_S):
                    self.menu_index = (self.menu_index + 1) % 2

                if pyxel.btnp(pyxel.KEY_RETURN):
                    self.state = STATE_GAME
            return

        #GAME:
        if self.state == STATE_GAME:
            moving = False

            if pyxel.btn(pyxel.KEY_D):
                self.player_x += 1
                self.face_right = True
                moving = True

            if pyxel.btn(pyxel.KEY_A):
                self.player_x -= 1
                self.face_right = False
                moving = True

            if pyxel.btn(pyxel.KEY_W):
                self.player_y -= 1
                moving = True

            if pyxel.btn(pyxel.KEY_S):
                self.player_y += 1
                moving = True

            if pyxel.btn(pyxel.KEY_Q):
                pyxel.quit()

            # Keep player inside the top screen bounds
            if self.player_x < 0:
                self.player_x = 0
            if self.player_x > TOP_SCREEN_WIDTH - 8:
                self.player_x = TOP_SCREEN_WIDTH - 8
            if self.player_y < 0:
                self.player_y = 0
            if self.player_y > TOP_SCREEN_HEIGHT - 8:
                self.player_y = TOP_SCREEN_HEIGHT - 8
            
            # Animate only if moving
            if moving:
                self.on_foot = (pyxel.frame_count // 10) % 2
            else:
                self.on_foot = 0

    def draw(self):
        pyxel.cls(0)

        if self.state == STATE_LOADING:
            self.draw_loading()
        elif self.state == STATE_MENU:
            self.draw_menu()
        elif self.state == STATE_GAME:
            self.draw_game()

    def draw_loading(self):
        loading_screen()

    def draw_menu(self):
        pyxel.text(170, 100, "START NIGHT 1", 7 if self.menu_index == 0 else 5)
        pyxel.text(170, 120, "CONTINUE", 7 if self.menu_index == 1 else 5)

    def draw_game(self):
        # Draw top screen content
        # Draw character based on direction and animation state
        if self.face_right:
            if self.on_foot:
                pyxel.blt(self.player_x, self.player_y, 0, 36, 0, 7, 16, 0)
            else:
                pyxel.blt(self.player_x, self.player_y, 0, 52, 0, 7, 16, 0)
        else:
            if self.on_foot:
                pyxel.blt(self.player_x, self.player_y, 0, 20, 16, 8, 16, 0)
            else:
                pyxel.blt(self.player_x, self.player_y, 0, 36, 16, 8, 16, 0)

        # Draw a visible bottom screen area (centered horizontally)
        top_y = TOP_SCREEN_HEIGHT
        pyxel.rect(BOTTOM_X_OFFSET, top_y, BOTTOM_SCREEN_WIDTH, BOTTOM_SCREEN_HEIGHT, 7)
        pyxel.text(BOTTOM_X_OFFSET + 6, top_y + 6, "Game Stats", 0)

def loading_screen():

    cx = TOP_SCREEN_WIDTH // 2
    cy = TOP_SCREEN_HEIGHT // 2
    pie_x = cx - 8
    pie_y = cy - 8

    slice_index = (pyxel.frame_count // 8) % 4

    # Each slice is 8x8
    if slice_index >= 0:
        pyxel.blt(pie_x, pie_y, 0, 0, 0, 8, 8, 0)

    if slice_index >= 1:
        pyxel.blt(pie_x + 8, pie_y, 0, 8, 0, 8, 8, 0)

    if slice_index >= 2:
        pyxel.blt(pie_x, pie_y + 8, 0, 0, 8, 8, 8, 0)

    if slice_index >= 3:
        pyxel.blt(pie_x + 8, pie_y + 8, 0, 8, 8, 8, 8, 0)

def carChase():
    pass


def night1():
    pass
            

if __name__ == "__main__":
    App()