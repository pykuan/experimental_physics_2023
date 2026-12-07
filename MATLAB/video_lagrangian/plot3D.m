x=zeros(1,2001);
y=zeros(1,2001);
z=zeros(1,2001);
t=linspace(0,20,2001);

%IC
k=1;
m=1;
l=10;%彈簧長
L=20;%擺長

x(1)=10;%t=0
y(1)=0;
z(1)=L-sqrt(L^2-x(1)^2);
x(2)=10;%t=1dt
y(2)=0;
z(2)=L-sqrt(L^2-x(2)^2);
dt=0.01;
grav=0.1;

%loop
%約束條件:x^2+y^2+(L-z)^2=L^2

for n=3:2001
    x(n)=diff_central_x(k,m,l,x(n-1),y(n-1),z(n-1),x(n-2),dt);
    y(n)=diff_central_y(k,m,l,x(n-1),y(n-1),z(n-1),y(n-2),dt);
    z(n)=L-sqrt(L^2-x(n)^2-y(n)^2);
end


%影片
video=VideoWriter('test_video_3D','MPEG-4');
video.FrameRate=30;
open(video);
tic
for n=1:2001
    spring1x=linspace(-10,x(n),100);
    spring1y=linspace(0,y(n),100);
    spring1z=linspace(0,z(n),100);
    spring2x=linspace(10,x(n),100);
    spring2y=linspace(0,y(n),100);
    spring2z=linspace(0,z(n),100);
    pendulumx=linspace(0,x(n),100);
    pendulumy=linspace(0,y(n),100);
    pendulumz=linspace(L,z(n),100);
    plot3(0,0,L,'k.',l,0,0,'k.',-l,0,0,'k.',spring1x,spring1y,spring1z,'k--',spring2x,spring2y,spring2z,'k--',pendulumx,pendulumy,pendulumz,'k-', ...
        x(n),y(n),z(n),'o', ...
        x(n),y(n),0,'r.',L,y(n),z(n),'r.',x(n),L,z(n),'r.');



    xlim([-L,L])
    ylim([-L,L])
    zlim([0,L])
    grid on;
    drawnow update;
    frame=getframe(gcf);
    writeVideo(video,frame);
end
toc
close(video);


%x"+f(x,y,z)=0, y"+g(x,y,z)y=0, z"+(g(x,y,z)+g)z=0
%差分
function D = diff_central_x(k,m,l,x_,y_,z_,x__,dt)
    F = f(k,m,l,x_,y_,z_);
    D = -f(k,m,l,x_,y_,z_)*dt^2 + 2*x_-x__;

    %f
    function F = f(k,m,l,x_,y_,z_)
        l1=sqrt((l+x_)^2+y_^2+z_^2);
        l2=sqrt((l-x_)^2+y_^2+z_^2);
        F=k/m*((l1-l)*(l+x_)/l1-(l2-l)*(l-x_)/l2);
    end
end

function D = diff_central_y(k,m,l,x_,y_,z_,y__,dt)
    G = g(k,m,l,x_,y_,z_);
    D = -g(k,m,l,x_,y_,z_)*y_*dt^2 + 2*y_-y__;

    %g
    function G = g(k,m,l,x_,y_,z_)
        l1=sqrt((l+x_)^2+y_^2+z_^2);
        l2=sqrt((l-x_)^2+y_^2+z_^2);
        G=k/m*((l1-l)/l1+(l2-l)/l2);
    end
end
    
function D = diff_central_z(k,m,l,x_,y_,z_,z__,dt,grav)
    G = g(k,m,l,x_,y_,z_);
    D = -(g(k,m,l,x_,y_,z_)*z_+grav)*dt^2 + 2*z_-z__;

    %g
    function G = g(k,m,l,x_,y_,z_)
        l1=sqrt((l+x_)^2+y_^2+z_^2);
        l2=sqrt((l-x_)^2+y_^2+z_^2);
        G=k/m*((l1-l)/l1+(l2-l)/l2);
    end
end
