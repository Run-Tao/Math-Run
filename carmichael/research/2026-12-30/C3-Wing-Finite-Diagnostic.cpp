#include <algorithm>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using i64=long long;
struct Row { i64 a,k,h,s,m,q,D; };
i64 pw(i64 t,int e){i64 v=1;while(e--)v*=t;return v;}
i64 inv(i64 x,i64 m){i64 x0=0,x1=1,b=m; x%=m;while(x){i64 z=b/x; i64 tx=b-z*x;b=x;x=tx;i64 y=x0-z*x1;x0=x1;x1=y;}if(b!=1)return -1;return (x0%m+m)%m;}
bool prime(int p){if(p<2)return false;for(int j=2;j*j<=p;j++)if(p%j==0)return false;return true;}
int main(int argc,char**argv){int T=argc>1?std::atoi(argv[1]):3; i64 A=pw(T,4),B=pw(T,5),M=pw(T,7),H=pw(T,6),K=pw(T,3);std::vector<Row> W; i64 squares=0,full=0;for(i64 a=A;a<2*A;a++)for(i64 k=K;k<2*K;k++){i64 t=1+a*a*k;for(i64 h=H;h<2*H;h++){i64 m=a*k-h;if(m<M||m>=2*M)continue;i64 it=inv(t,h);if(it<0)continue;i64 s0=((h-(a%h))*it)%h;i64 s=s0>=2*B?s0:s0+((2*B-s0+h-1)/h)*h;for(;s<4*B;s+=h){i64 q=(t*s+a)/h-a*s; if(q<B*B||q>=4*B*B||std::gcd(q,s)!=1||std::gcd(q,a)!=1)continue;i64 D=s*s-4*q;if(D<=0)continue;W.push_back({a,k,h,s,m,q,D}); i64 z=(i64)std::sqrt((long double)D);while((z+1)*(z+1)<=D)z++;while(z*z>D)z--;if(z*z==D){squares++;if((s-z)%2==0){i64 b=(s-z)/2,c=(s+z)/2;if(b>=B&&b<2*B&&c>=B&&c<2*B&&a<b&&b<c&&std::gcd(a,b)==1&&std::gcd(a,c)==1&&std::gcd(b,c)==1)full++;}}}}}
std::cout<<"T="<<T<<" A="<<A<<" B="<<B<<" M="<<M<<" W="<<W.size()<<" square="<<squares<<" exact_full_box="<<full<<"\n";
std::vector<i64> discr; discr.reserve(W.size());for(const auto& row: W) discr.push_back(row.D);std::sort(discr.begin(),discr.end()); i64 distinct=0, maxw=0, energy=0; for(size_t i=0;i<discr.size();){size_t j=i+1;while(j<discr.size()&&discr[j]==discr[i])j++;i64 w=j-i;distinct++;maxw=std::max(maxw,w);energy+=w*w;i=j;}std::cout<<"distinct_D="<<distinct<<" maxw="<<maxw<<" energy="<<energy<<" energy_over_M2C="<<(double)((long double)energy/((long double)M*M*B))<<"\n";
for(int pp: {T*T,T*T*T,T*T*T*T}){if(argc>2&&pp>std::atoi(argv[2]))continue;std::vector<int> ps;for(int p=std::max(3,pp);p<2*pp;p++)if(prime(p))ps.push_back(p);if(ps.size()<2)continue;std::vector<std::vector<int8_t>> lg;for(int p:ps){std::vector<int8_t>x(p,-1);x[0]=0;for(int i=1;i<p;i++)x[i64(i)*i%p]=1;lg.push_back(x);}std::vector<i64> corr(ps.size()*ps.size(),0);std::vector<int8_t> sign(ps.size());for(auto&r:W){for(size_t i=0;i<ps.size();i++)sign[i]=(r.h%ps[i]==0)?0:lg[i][r.D%ps[i]];for(size_t i=0;i<ps.size();i++)for(size_t j=i+1;j<ps.size();j++)corr[i*ps.size()+j]+=(int)sign[i]*(int)sign[j];}long double avg=0; i64 mx=0;int pairs=0;for(size_t i=0;i<ps.size();i++)for(size_t j=i+1;j<ps.size();j++){i64 x=std::abs(corr[i*ps.size()+j]);avg+=x;mx=std::max(mx,x);pairs++;}avg/=pairs;std::cout<<"P="<<pp<<" primes="<<ps.size()<<" abs_mean="<<(double)avg<<" max="<<mx<<" normalized="<<(double)(avg/W.size())<<" empirical_eta="<<(double)(std::log((long double)W.size()/std::max(avg,(long double)1))/std::log((long double)pp))<<"\n";}
}
