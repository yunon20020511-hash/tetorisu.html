import pygame,random,math;pygame.init();s=pygame.display.set_mode((400,400));d=20;p=[1,1];ghosts=[[10,10],[15,5],[5,15]]
walls={(x,y)for x in range(20)for y in range(20)if x==0 or y==0 or x==19 or y==19 or (x%4==0 and y%4==0)}
dots={(x,y)for x in range(20)for y in range(20)if(x,y)not in walls};mouth,openM=True,0;score=0
while 1:
 for e in pygame.event.get(): 
  if e.type==pygame.QUIT:exit()
 s.fill((10,0,40));[pygame.draw.circle(s,(255,255,0),(x*d+10,y*d+10),3)for x,y in dots];[pygame.draw.rect(s,(0,0,200),(x*d,y*d,d,d))for x,y in walls]
 k=pygame.key.get_pressed();nx,ny=p[0]+(k[pygame.K_RIGHT]-k[pygame.K_LEFT]),p[1]+(k[pygame.K_DOWN]-k[pygame.K_UP])
 if (nx,ny)not in walls:p=[nx,ny];score+=1;dots-={tuple(p)}
 for g in ghosts:g[0]+=random.choice([-1,0,1]);g[1]+=random.choice([-1,0,1]);g[0]=max(1,min(18,g[0]));g[1]=max(1,min(18,g[1]))
 angle=45 if openM else 0;openM=not openM;pygame.draw.arc(s,(255,215,0),(p[0]*d,p[1]*d,d,d),math.radians(angle),math.radians(360-angle),d)
 [pygame.draw.circle(s,(255,0,0),(g[0]*d+10,g[1]*d+10),d-2)for g in ghosts];pygame.draw.rect(s,(255,255,255),(0,0,80,20));pygame.display.set_caption(f"Score:{score}")
 if p in ghosts or not dots:break
 pygame.display.flip();pygame.time.delay(120)
