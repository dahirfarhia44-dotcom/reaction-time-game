#this game basically checks how long one takes to react!

import random
import time 

print("You have to get ready. Draw could appear at any moment.When you see it press Enter fast.")

# wait a random amount of time.
wait = random.uniform(1, 20)
time.sleep(wait)

#the signal!
print("Draw!")
start = time.time()  ## remember the exact moment we said DRAW

# wait for the player to press Ente
# remember the moment they responded
input()
end = time.time()


reaction = end - start
print("Your reaction time was", round(reaction, 3), "seconds.")


