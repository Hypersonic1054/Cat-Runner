import pygame
import sys

# Initialize Pygame
pygame.init()

# Screen dimensions
screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Cat Runner")

# Colors
WHITE = (255, 255, 255)

# Cat variables
cat_width = 60
cat_height = 60
cat_x = 50
cat_y = screen_height - cat_height - 10  # Start at ground level
cat_velocity_y = 0  # Initial vertical velocity (no movement)
gravity = 0.8  # How fast the cat falls (can be adjusted)
jump_power = -15  # How strong the jump is (negative for upward force)
is_jumping = False  # Flag to check if the cat is in the air

# Cat sprite (using a placeholder rectangle for now)
cat_sprite = pygame.Surface((cat_width, cat_height))
cat_sprite.fill((255, 105, 180))  # Filling it with a pink color for now

# Main game loop
running = True
while running:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False  # Exit the game loop if the window is closed

    # Key events for jumping (Spacebar, Up Arrow, W)
    keys = pygame.key.get_pressed()  # Check if any of the jump keys are pressed
    if not is_jumping:  # Only allow jumping if the cat is on the ground
        if keys[pygame.K_UP] or keys[pygame.K_SPACE] or keys[pygame.K_w]:
            cat_velocity_y = jump_power  # Apply the jump force
            is_jumping = True  # Set the cat as jumping

    # Apply gravity if the cat is jumping or falling
    if is_jumping:
        cat_velocity_y += gravity  # Apply gravity (accelerates the fall)
        cat_y += cat_velocity_y  # Move the cat vertically based on velocity

        # Prevent the cat from going below the ground
        if cat_y >= screen_height - cat_height - 10:
            cat_y = screen_height - cat_height - 10  # Set the cat on the ground
            is_jumping = False  # The cat is no longer jumping
            cat_velocity_y = 0  # Reset vertical velocity after landing

    # Fill the screen with a white background
    screen.fill(WHITE)

    # Draw the cat sprite (use the cat's x, y position)
    screen.blit(cat_sprite, (cat_x, cat_y))

    # Update the screen
    pygame.display.flip()

    # Frame rate (60 frames per second)
    pygame.time.Clock().tick(60)

# Quit Pygame and exit
pygame.quit()
sys.exit()
