import pygame
from constants import *
from logger import log_state
from logger import log_event
from player import *
from asteroid import *
from asteroidfield import *
from circleshape import *
import sys

def main():
	print("Starting Asteroids with pygame version: " + pygame.version.ver)
	print("Screen width:", SCREEN_WIDTH)
	print("Screen height:", SCREEN_HEIGHT)

	pygame.init()
	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

	clock = pygame.time.Clock()
	dt = 0

	updatable = pygame.sprite.Group()
	drawable = pygame.sprite.Group()
	Player.containers = (updatable, drawable)
	asteroids = pygame.sprite.Group()
	Asteroid.containers = (asteroids, updatable, drawable)
	AsteroidField.containers = (updatable, )
	shots = pygame.sprite.Group()
	Shot.containers = (shots, updatable, drawable)

	x = SCREEN_WIDTH / 2
	y = SCREEN_HEIGHT / 2
	player = Player(x, y)
	field = AsteroidField()

	while True:
		log_state()
		for event in pygame.event.get():
    			if event.type == pygame.QUIT:
        			return

		screen.fill("black")
		#player.update(dt)
		updatable.update(dt)
		for asteroid in asteroids:
			if asteroid.collides_with(player) == True:
				log_event("player_hit")
				print("Game over!")
				sys.exit()
		for asteroid in asteroids:
			for shot in shots:
				if shot.collides_with(asteroid) == True:
					log_event("asteroid_shot")
					shot.kill()
					asteroid.split()
		#player.draw(screen)
		for drawables in drawable:
			drawables.draw(screen)
		pygame.display.flip()
		clock.tick(60)
		dt = clock.get_time() / 1000



if __name__ == "__main__":
	main()
