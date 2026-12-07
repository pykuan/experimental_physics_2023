theta=zeros(1,2001);
t=linspace(0,20,2001);

%IC
m=1;
l=10;%彈簧
L=10;%擺錘
theta(1)=0.8;%t=0
theta(2)=0.8;%t=1dt
dt=0.01;
grav=0.1;

T=zeros(1,5);
k=zeros(1,5);

%loop
k(1)=1;
for n=3:2001
    theta(n)=diff_central_theta(1,m,L,theta(n-1),theta(n-2),dt,grav);
end
for n=1:2001
    if theta(n)>0
        T(1)=t(n);
    else
        break;
    end
end

%loop
k(2)=2;
for n=3:2001
    theta(n)=diff_central_theta(2,m,L,theta(n-1),theta(n-2),dt,grav);
end
for n=1:2001
    if theta(n)>0
        T(2)=t(n);
    else
        break;
    end
end

%loop
k(3)=3;
for n=3:2001
    theta(n)=diff_central_theta(3,m,L,theta(n-1),theta(n-2),dt,grav);
end
for n=1:2001
    if theta(n)>0
        T(3)=t(n);
    else
        break;
    end
end

%loop
k(4)=10;
for n=3:2001
    theta(n)=diff_central_theta(10,m,L,theta(n-1),theta(n-2),dt,grav);
end
for n=1:2001
    if theta(n)>0
        T(4)=t(n);
    else
        break;
    end
end

%loop
k(5)=20;
for n=3:2001
    theta(n)=diff_central_theta(20,m,L,theta(n-1),theta(n-2),dt,grav);
end
for n=1:2001
    if theta(n)>0
        T(5)=t(n);
    else
        break;
    end
end

T=T*4
disp(k);
disp(T);
T_=[sqrt(1/2),sqrt(1/4),sqrt(1/6),sqrt(1/20),sqrt(1/40)]*2*pi;
disp(T_);

plot(k,T,k,T_)




%差分
function D = diff_central_theta(k,m,l,theta_,theta__,dt,grav)
    D = f(k,m,l,theta_,grav)*dt^2+2*theta_-theta__;

    %f
    function F = f(k,m,l,theta_,grav)
        F=-grav/l*theta_-2*k/m*theta_*(1-theta_^2/2);
    end

end

