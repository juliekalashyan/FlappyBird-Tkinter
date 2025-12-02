import tkinter as tk
import random

WINDOW_WIDTH = 400
WINDOW_HEIGHT = 600
BIRD_SIZE = 20
GRAVITY = 0.5
JUMP_STRENGTH = -8
PIPE_WIDTH = 60
PIPE_GAP = 150
PIPE_SPEED = 5

class FlappyBirdGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Flappy Bird Lite")
        
        self.canvas = tk.Canvas(root, width=WINDOW_WIDTH, height=WINDOW_HEIGHT, bg="#fffacd")
        self.canvas.pack()
        
        self.bird = self.canvas.create_oval(50, WINDOW_HEIGHT // 2 - BIRD_SIZE // 2, 50 + BIRD_SIZE, WINDOW_HEIGHT // 2 + BIRD_SIZE // 2, fill="red")
        self.bird_velocity = 0

        self.pipes = []
        self.score = 0
        self.time_elapsed = 0  # Ժամանակի հաշվարկի փոփոխական վայրկյաններով
        self.running = True  # Սահմանում ենք խաղի ընթացիկ վիճակը

        self.score_text = self.canvas.create_text(
            WINDOW_WIDTH // 2, 20, 
            anchor="n", 
            text=f"Score: {self.score}", 
            font=("Arial", 16), 
            fill="navy blue"
        )
        self.time_text = self.canvas.create_text(
            WINDOW_WIDTH // 2, 50, 
            anchor="n", 
            text=f"Time: 00:00", 
            font=("Arial", 16), 
            fill="navy blue"
        )

        self.root.bind("<space>", self.jump)
        
        self.spawn_pipe()
        self.update()
        self.update_time()

    def jump(self, event):
        self.bird_velocity = JUMP_STRENGTH

    def spawn_pipe(self):
        if not self.running:
            return
        pipe_top_height = random.randint(50, WINDOW_HEIGHT - PIPE_GAP - 50)
        pipe_bottom_y = pipe_top_height + PIPE_GAP

        pipe_top = self.canvas.create_rectangle(
            WINDOW_WIDTH, 0, WINDOW_WIDTH + PIPE_WIDTH, pipe_top_height, fill="green"
        )
        pipe_bottom = self.canvas.create_rectangle(
            WINDOW_WIDTH, pipe_bottom_y, WINDOW_WIDTH + PIPE_WIDTH, WINDOW_HEIGHT, fill="green"
        )

        self.pipes.append((pipe_top, pipe_bottom))
        self.root.after(1500, self.spawn_pipe)

    def update(self):
        if not self.running:
            return
        self.bird_velocity += GRAVITY
        self.canvas.move(self.bird, 0, self.bird_velocity)

        bird_coords = self.canvas.coords(self.bird)
        if bird_coords[1] <= 0 or bird_coords[3] >= WINDOW_HEIGHT:
            self.game_over()
            return

        for pipe_top, pipe_bottom in self.pipes:
            self.canvas.move(pipe_top, -PIPE_SPEED, 0)
            self.canvas.move(pipe_bottom, -PIPE_SPEED, 0)

        for pipe_top, pipe_bottom in self.pipes:
            if self.check_collision(self.bird, pipe_top) or self.check_collision(self.bird, pipe_bottom):
                self.game_over()
                return

        new_pipes = []
        for pipe_top, pipe_bottom in self.pipes:
            if self.canvas.coords(pipe_top)[2] > 0:
                new_pipes.append((pipe_top, pipe_bottom))
            else:
                self.score += 1
                self.canvas.itemconfig(self.score_text, text=f"Score: {self.score}")
        self.pipes = new_pipes

        self.canvas.tag_raise(self.score_text)
        self.canvas.tag_raise(self.time_text)

        self.root.after(20, self.update)

    def update_time(self):
        if not self.running:
            return
        self.time_elapsed += 1
        minutes = self.time_elapsed // 60
        seconds = self.time_elapsed % 60
        time_formatted = f"{minutes:02}:{seconds:02}"  # MM:SS տեսք
        self.canvas.itemconfig(self.time_text, text=f"Time: {time_formatted}")
        self.root.after(1000, self.update_time)

    def check_collision(self, bird, pipe):
        bird_coords = self.canvas.coords(bird)
        pipe_coords = self.canvas.coords(pipe)
        return not (
            bird_coords[2] < pipe_coords[0] or
            bird_coords[0] > pipe_coords[2] or
            bird_coords[3] < pipe_coords[1] or
            bird_coords[1] > pipe_coords[3]
        )

    def game_over(self):
        self.running = False

        # Թաքցնում ենք Score և Time ցուցանակները
        self.canvas.itemconfig(self.score_text, state="hidden")
        self.canvas.itemconfig(self.time_text, state="hidden")

        minutes = self.time_elapsed // 60
        seconds = self.time_elapsed % 60
        time_formatted = f"{minutes:02}:{seconds:02}"  # MM:SS ձևաչափ

        # Ցուցադրում ենք Game Over և վերջնական արդյունքը
        self.canvas.create_text(
            WINDOW_WIDTH // 2, 
            WINDOW_HEIGHT // 2 - 20, 
            text="Game Over", 
            font=("Arial Bold", 28), 
            fill="red"
        )
        self.canvas.create_text(
            WINDOW_WIDTH // 2, 
            WINDOW_HEIGHT // 2 + 20, 
            text=f"Final Score: {self.score}", 
            font=("Arial Bold", 20), 
            fill="red"
        )
        self.canvas.create_text(
            WINDOW_WIDTH // 2, 
            WINDOW_HEIGHT // 2 + 50, 
            text=f"Total Time: {time_formatted}", 
            font=("Arial Bold", 20), 
            fill="red"
        )
        self.root.after(4000, self.root.destroy)

root = tk.Tk()
game = FlappyBirdGame(root)
root.mainloop()
