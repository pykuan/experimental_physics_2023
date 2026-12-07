x=zeros(1,2001);
y=zeros(1,2001);
t=linspace(0,20,2001);

%IC
k=1;
m=1;
l=10;
x(1)=1;%t=0
y(1)=1;
x(2)=1;%t=1dt
y(2)=1;
dt=0.01;

%loop
for n=3:2001
    x(n)=diff_central_x(k,m,l,x(n-1),y(n-1),x(n-2),dt);
    y(n)=diff_central_y(k,m,l,x(n-1),y(n-1),y(n-2),dt);
end

xx=cos(sqrt(2*k/m)*t)
plot(t,x,t,y,t,xx);

%x"+f(x,y)x+g(x,y)=0, y"+f(x,y)y=0
%差分
function D = diff_central_x(k,m,l,x_,y_,x__,dt)
    F = f(k,m,l,x_,y_);
    G = g(k,m,l,x_,y_);
    D = -(f(k,m,l,x_,y_)*x_+g(k,m,l,x_,y_))*dt^2 + 2*x_-x__;

    %f
    function F = f(k,m,l,x,y)
        l1=sqrt((l+x)^2+y^2);
        l2=sqrt((l-x)^2+y^2);
        F=k/(m*l)*(l1+l2-2*l);
    end

    %g
    function G = g(k,m,l,x,y)
        l1=sqrt((l+x)^2+y^2);
        l2=sqrt((l-x)^2+y^2);
        G=k/m*(l1-l2);
    end
end

function D = diff_central_y(k,m,l,x_,y_,y__,dt)
    F = f(k,m,l,x_,y_);
    D = -(f(k,m,l,x_,y_)*y_)*dt^2 + 2*y_-y__;

    %f
    function F = f(k,m,l,x,y)
        l1=sqrt((l+x)^2+y^2);
        l2=sqrt((l-x)^2+y^2);
        F=k/(m*l)*(l1+l2-2*l);
    end
end
    
