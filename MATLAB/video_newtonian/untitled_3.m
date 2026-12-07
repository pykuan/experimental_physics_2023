theta=zeros(1,2001);
t=linspace(0,20,2001);

%IC
k=1;
m=1;
l=10;%彈簧
L=10;%擺錘
theta(1)=0.17;%t=0
theta(2)=0.17;%t=1dt
dt=0.01;
grav=0.1;

%loop
for n=3:2001
    theta(n)=diff_central_theta(k,m,L,theta(n-1),theta(n-2),dt,grav);
end

%週期
for n=1:2001
    if theta(n)>0
        T=t(n);
    else
        break;
    end
end


x=L*sin(theta);
z=L*(1-cos(theta));
% plot(t,x,t,z)
% legend('Horizontal displacement','Vertical displacement')



%影片
% video=VideoWriter('video','MPEG-4');
% video.FrameRate=30;
% open(video);
% tic
% for n=1:2001
%     spring1x=linspace(-10,x(n),100);
%     spring1z=linspace(0,z(n),100);
%     spring2x=linspace(10,x(n),100);
%     spring2z=linspace(0,z(n),100);
%     pendulumx=linspace(0,x(n),100);
%     pendulumz=linspace(L,z(n),100);
%     plot(spring1x,spring1z,'k--',spring2x,spring2z,'k--',pendulumx,pendulumz,'k-',x(n),z(n),'o');
% 
%     xlim([-l,l])
%     ylim([-0.8,L])
%     title(0.01*(n-1))
%     drawnow update;
%     frame=getframe(gcf);
%     writeVideo(video,frame);
% end
% toc
% close(video);



%差分
function D = diff_central_theta(k,m,l,theta_,theta__,dt,grav)
    D = f(k,m,l,theta_,grav)*dt^2+2*theta_-theta__;

    %f
    function F = f(k,m,l,theta_,grav)
        F=-grav/l*theta_-2*k/m*theta_*(1-theta_^2/2);
    end

end

