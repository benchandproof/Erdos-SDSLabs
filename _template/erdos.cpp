#include <bits/stdc++.h>
#include <ext/pb_ds/assoc_container.hpp>
#include <ext/pb_ds/tree_policy.hpp>  
#include <functional>
 
using namespace::std;
using namespace __gnu_pbds;
 
#define ll long long int
typedef set<ll> si;
typedef multiset<ll> mi;
typedef vector<ll> vi;
typedef pair<ll,ll> pi;
typedef vector<pair<ll,ll>> vp;
typedef tree<ll, null_type, less<ll>, rb_tree_tag, tree_order_statistics_node_update>  os;  
#define all(v) v.begin(),v.end()
#define mod 1000000007
#define mod2 998244353
#define ub upper_bound
#define lb lower_bound
#define f first
#define s second
#define pb push_back
#define mp make_pair
#define fast ios_base::sync_with_stdio(false); cin.tie(nullptr); cout.tie(nullptr)
#define fab(i,a,b) for(ll i = a; i<b; i++)
#define fn(i,n) for(ll i = 0; i<n; i++)
#define fa(i,a) for(auto i : a)
#define nl cout<<"\n"

ll gcd(ll a, ll b){return (ll)b == 0 ? (ll)a : gcd((ll)b, (ll)a % (ll)b);}
ll power(ll a, ll b, ll modi){
    ll res = 1;
    while(b > 0){
    if(b&1)
        res = (res * a) % modi;
    a = (a * a) % modi;
    b >>= 1; 
    }
    return res%modi;
}
ll modinv(ll x, ll modi){return power(x, modi - 2, modi);}
void arrinp(ll c[], ll n){fn(i,n){cin>>c[i];}}

vector<bool> SieveOfEratosthenes(ll n){
    vector<bool> prime;
    fn(i, n+1){prime.pb(true);}

    for (ll p = 2; p * p <= n; p++) {
        if (prime[p] == true) {
            for (ll i = p * p; i <= n; i += p)
                prime[i] = false;
        }
    }
    return prime;
}

void solve(){

}

int main(){
    fast;
    freopen("input.txt","r",stdin);freopen("output.txt","w",stdout);
    solve();nl;
    return 0;
}