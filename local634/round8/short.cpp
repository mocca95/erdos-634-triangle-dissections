// Path test using one extra run per path.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <map>
#include <vector>
using namespace std;
using I=long long;
constexpr int b=19;
struct Point {I x,y;};
Point operator+(Point a,Point c){return {a.x+c.x,a.y+c.y};}
Point operator*(I n,Point a){return {n*a.x,n*a.y};}
I det(Point a,Point c){return a.x*c.y-a.y*c.x;}
I side(Point a,Point c,Point q){return det(a,c)+det(c,q)+det(q,a);}
int mod(int i){return (i%3+3)%3;}
struct Step {int idx,sign,n;};
struct Run {int idx,n; I height;};
using Word=vector<Run>;
using Key=pair<int,I>;
using Options=map<Key,vector<Word>>;
struct Search {
  int D,sense;
  I unit;
  Point dirs[15],C[3];
  Point d(int i){return dirs[7+i];}
  vector<Step> hands[3];
  I shift[3];
  Options opt[3];
  I tested=0, area=0, remain=0;
  explicit Search(int D):D(D),sense(D==10?1:-1){
    unit=I(D)*D*D*D*D;
    dirs[7]={unit,0};
    dirs[7-sense]={0,-unit};
    dirs[7+sense]={-(b-D)*unit/D,unit};
    for(int t:{-1,1})for(int h=1;h<=4;h++){
      Point u=d(h*t);
      assert(u.x%D==0 && u.y%D==0);
      dirs[7+(h+1)*t]=(D-b)*Point{u.x/D,u.y/D}+(-1)*d((h-1)*t);
    }
    C[D==10?2:0]={0,0};C[1]={0,b*D*unit};C[D==10?0:2]={b*(b-D)*unit,0};
  }
  bool inside(Point q,bool strict){
    for(int k=0;k<3;k++)if(sense*side(C[mod(k-1)],C[k],q)<int(strict))return false;
    return true;
  }
  void words(int k,Point p,Word &w,int last,int sgn,I a,int extra,int active){
    if(!active){
      if(inside(p,true))opt[k][{sgn,a-shift[k]}].push_back(w);
      return;
    }
    for(auto &t:hands[k]){
      if(!t.n||t.idx==last)continue;
      if(!w.empty()){
        int diff=t.idx-last;
        if(t.sign==sgn){
          if(diff!=3*sgn*sense)continue;
        }else if(diff*sgn!=1 && diff*sgn!=-2)continue;
      }
      Point v=(-sense*t.sign)*d(t.idx);
      I y=det(d(t.idx),p);
      for(int n=t.n;n>0;n--){
        bool split=n<t.n;
        if(split&&(!extra||active==1))break;
        Point q=p+n*v;
        if(!inside(q,false))continue;
        w.push_back({t.idx,n,y});
        t.n-=n;
        words(k,q,w,t.idx,t.sign,a+det(p,q),extra-split,active-!split);
        t.n+=n;
        w.pop_back();
      }
    }
  }
  bool lines(const Word& a,const Word& c,const Word& g){
    map<Key,int> h;
    for(int j=-1;j<=1;j++)h[{j,det(d(j),C[mod(j)])}]=-b*(j?D:b-D);
    for(auto p:{&a,&c,&g})for(auto r:*p)h[{r.idx,r.height}]+=r.n;
    for(auto &elem:h)if(elem.second%D)return false;
    return true;
  }
  void profile(int lo, const array<int,5>& J){
    int sum=0,share[3]={},num[3]={};
    for(auto &a:hands)a.clear();
    for(int k=0;k<5;k++){
      int j=k+lo,rho=b*(j>=-1)-sum;
      sum+=J[k];share[mod(j)]+=J[k];
      int u=9*J[k]+rho,v=10*J[k]-rho;
      if(min(u,v)<0)return;
      if(D==9)swap(u,v);
      if(u){hands[mod(j+2)].push_back({j+2,1,u});num[mod(j+2)]++;}
      if(v){hands[mod(j)].push_back({j+1,-1,v});num[mod(j)]++;}
    }
    for(int count:num)if(!count)return;
    tested++;
    I total=side(C[0],C[1],C[2]);
    shift[0]=0;
    for(int k=1;k<3;k++)shift[k]=shift[k-1]+total/b*share[k]-det(C[k-1],C[k]);
    Word w;
    int order[]={0,1,2};
    sort(order,order+3,[&](int a,int c){return num[a]<num[c];});
    for(int j=0;j<3;j++){
      int k=order[j];
      opt[k].clear();
      words(k,C[k],w,99,0,0,1,num[k]);
      if(opt[k].empty())return;
      if(j==1){
        bool ok=false;
        for(auto &t:opt[k])if(opt[order[0]].count(t.first)){ok=true;break;}
        if(!ok)return;
      }
    }
    for(auto &t:opt[order[0]]){
      const auto &key=t.first;
      auto x=opt[order[1]].find(key), y=opt[order[2]].find(key);
      if(x==opt[order[1]].end()||y==opt[order[2]].end())continue;
      for(auto &a:t.second)for(auto &c:x->second)for(auto &g:y->second){
        area++;
        if(lines(a,c,g)){
          if(remain<3){
            cout<<"Residual D="<<D<<" lo="<<lo;
            for(int j:J)cout<<" "<<j;
            cout<<endl;
          }
          remain++;
        }
      }
    }
  }
};
int main(){
  for(int D:{10,9}){
    Search s(D);
    for(int lo=-6;lo<=-1;lo++)
    for(int a=1;a<16;a++)for(int c=1;c<17-a;c++)
    for(int g=1;g<18-a-c;g++)for(int h=1;h<19-a-c-g;h++)
       s.profile(lo,{a,c,g,h,19-a-c-g-h});
    cout<<"D="<<D<<" profiles "<<s.tested<<" area triples "<<s.area<<" remaining "<<s.remain<<endl;
  }
}
