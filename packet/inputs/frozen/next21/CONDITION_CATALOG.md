# O3で既存の十分条件として引く判定式

> 公開用証拠版（11月6日版を12月候補で改訂）。以下は2026-11-02〜05当時の数学的記録であり、当時の未完・候補・検査範囲を記す。原記録と編集後の対応は配布一式の SOURCE-EDITION.json に固定する。

入力commit `632dddae1fe83df6a38789f4ec00f6d426dc7b38` の next9〜20、Markdown361文書を固定した。
以下の46判定式の和集合を使う。[INCLUSIONS.md](INCLUSIONS.md) が各原文の含有を説明し、`CLAIM_REGISTRY.json` が361文書を個別に対応づける。
これは一般O3の証明でも、既存証明候補の独立点検でもない。一般OPEN1。

## 母集合Ωと共通の記号

Ωは次のすべてを満たすDFAの集合。
Q={*}⊔C、C=Z_m、bは*を固定してCを一巡、rank(a)=n−2、a⁻¹(*)はCの三点、x=a(*)∈C。
aは*を含む長さr+1の主周期、二本の鎖、E上の追加周期に分解される。
r≥2、2≤l≤L、e=|E|≥2、m=r+l+L+e、n=m+1。DFA全体の同期可能性を仮定する。
一般の三点の枝のΩ外はnext16/17/18等の別候補を使うが、本書の残余集合へ混ぜない。

- D_i=a^i(*)（1≤i≤r）、D={D_1,…,D_r}、x=D_1。
- Tは二鎖の点集合、Hは二根（深さ1）、h(p)は根からの深さ。E=C\(D∪T)。S=l+L。
- P_j=(a^j)⁻¹(*)、1≤j≤min(r,l)。この範囲ではCの三点、主周期点はD_(r−j+1)、鎖の深さはl−j+1/L−j+1。
- T_h={p∈T:h(p)≤h}、D_h={D_1,…,D_min(h,r)}。逆a^hが合法なのはD_hを避けるときで、T_hの点は消える。
- τ(z)=min_(p∈T)(h(p)+(z−p mod m)) は重み付き一点構成の費用、A_E=max_(z∈E)τ(z)。真の最短費用ではない。
- g≤Gは二根の短い/長い巡回間隔、g+G=m。A₀=min(G,m−l)、M=l+L−r、Q₀=max(floor(A₀/2),A₀−M)、η=g+l−r−Q₀−2。
- 表のAはK1〜28ではA₀、QはQ₀を指す。L系で使うA_Eと混同しない。G_geo/G_rankは費用の名であり、根間隔Gとは別。
- 逆前像グラフΓは、Cの三点以下の集合Bから B−1、及びx∉Bのとき (a|_(C\P_1))⁻¹(B\H) へ進む。各文字の費用1。
- ρはP_1から初めて二点以下へ縮むまでのΓ距離。UPのUは固定next16/PROOF §UPの配置を残す一点・二点費用そのもの。
- 合法な逆操作の証人eηを*から数える場合、最初の逆aもCηに含む。P_jからの構成では最初のj文字を総費用に含む。
- φはE上のaの逆置換。周期長と、同じ周期内の向き付き位相を区別する。語の逆操作列を逆順に読むと実語になる。
- 回転量k,sは原則0,…,m−1の整数、逆aの深さhは正の整数。合法な到達列は実際に読む各文字の非負の費用を数える。
- 循環区間は端点を明示しないとき整数代表の範囲。q_Dは巡回順でのDの連続成分数、q_shortは短鎖集合の成分数。

## R2/R3と局所表の定義

r=l=LはK2。r=l<Lでは長鎖根から短鎖根への正の距離sを使う。
s≤m/2はS_SHORT。s>m/2で短鎖根0・長鎖根g=m−sとしP_r={0,x,t}、max(x,t)≤2gはS_ARC。
その両方の外をR2とする。R3はr<l≤L。
R3で短い間隔の始点を座標0へ取るとき、どちらの根に長い鎖が付くかは仮定しない。

P_1は根を避ける。根H={0,g}で次の表は、単根接触1..Gと二根同時接触0..m−1の両方がないことの同値分類（next20/ROOT_OBSTRUCTIONS）。
合同式はmod m。いずれもP_1は相異なる三点、Hを避ける。

|局所型|合同式と三点|区間と追加条件|
|---|---|---|
|周期三|2x=g、3x=0、P_1={p,p+x,p+2x}|根回避|
|A|2x=g、P_1={p,p+x,p+2x}|3x≠0、4x≠0、G−g<p<g|
|B|3x=g、P_1={p,p+x,p+2x}|4x≠0、5x≠0、0<p<g、0<(p+x mod m)<g、G<(p+2x mod m)<m|
|C|δ=g−x、3δ=g、x=2δ、P_1={p,p+δ,p+2δ}|4δ≠0、5δ≠0、0<p<g、G<(p+δ mod m)<m、G<(p+2δ mod m)<m|

巻戻りAはG=2d、d<g<2d、x=m−d、P_1={p,p−d,p+g}、Δ=2d−g<p<g、p≠d。
巻戻りBはG=3d、x=m−d、P_1={p,p−d,p−2d}、d<p<g。
巻戻りCはG=3d、x=m−2d、同じ三点表示で2d−g<p<d。
B/Cの数値候補はd<g<2dを扱い、大きいgはK9。η≥0を「数値条件内」と呼ぶ。
η<0の一般P_1をこの表内へ限定してはいない。K9等は、実際に表内である対象だけへの条件である。

K11のk_*は六つの根差のうちxを避ける最小合法回転、κ=k_*−G。
巻戻りA/B/Cでは、それぞれ(k_*,κ)=(g+p,g+p−2d)、(2d+p,p−d)、(g+d+p,g+p−2d)。

K14〜16のLOWは、r=l<L、4d<m<5d、長鎖根0・短鎖根3d、D_1=2d、P_r={2d,3d,4d}。
h=L−r+1、Δ=5d−m、g=m−3d、w=2d+Δ。
K14でΔ=D_iの層j=r−i+1にwがあれば、その実深さtはi又はL−r+i。
A'=min(A₀,max(2d+Δ,t+d−Δ−1))、Q_A=max(floor(A'/2),A'−L)を使う。
K15は一般LOWでρ'=r、元のR2-BのP_1等式が同時にあるときだけρ'=min(r,p−d+1)。表のrhoはこのρ'。
K14/15/16はη≥0や元のP_1を必須としない。

K17〜23は数値R2-B、K24/25は数値R3-B/C、K26〜28は数値R2-Aの文脈を保つ。
「残る」又は「前段を外れた」は、原文で先に使った各費用窓・成分条件の否定を追加する制限であり、前提を省く語ではない。
その制限によって除かれる部分は、既に先の条件の和集合に入る。
K26〜28のθはP_r={0,m−d,m−θ}で1≤θ<Δ。K28はR2_A_COMPONENTS §4の先行費用・成分窓外で、d,2d∈Eを仮定する。
c=p−d+1、sはdの周期、同周期ならβはd→2dの位相、α=s−β、t_Eは2dの周期である。

## 判定式（順序固定）

以下の式にΩと上の文脈を論理積で付けたものをPred_iとする。論理和の優先順位は角括弧を優先する。
原文の科学的な前提は常に残し、表の短い式だけで広げない。source欄は固定snapshotへの参照名である。

|順/ID|条件式|固定原文|
|---|---|---|
|1 / K1|l<r|next20/RESIDUAL.md|
|2 / K2|l=r=L|next20/RESIDUAL.md|
|3 / K3|r≤l≤L かつ e≤3l+L−4r+1|next20/RESIDUAL.md|
|4 / K4|あるj,k,hで(P_j−k)∩D_h=∅、t=&#124;(P_j−k)∩T_h&#124;≥2、j+k+h+(3−t)A≤2m。ただしA=min(m−l,G)、Gは二根の長い間隔|next20/RESIDUAL.md|
|5 / K5|r≤l、L>r、ある1≤j≤r、0≤k<mで(P_j−k)∩H≠∅、D_1∉P_j−k、j+k+1+(m−r+A−1)≤2m|next20/RESIDUAL.md|
|6 / K6|r≤l、L>r、g+l−r−2≥Q、P_1がROOT_OBSTRUCTIONSの局所障害表の外。ただしg=m−G、Q=max(floor(A/2),A−(l+L−r))|next20/RESIDUAL.md|
|7 / K7|r≤l、L>r、N=3(l+L)−m−3r>0、3l+2L≥3r+1+A|next20/RESIDUAL.md|
|8 / K8|r≤l、L>r、m=3t、P_1={p,p+t,p+2t}|next20/RESIDUAL.md|
|9 / K9|P_1の局所障害A/B/Cのうち、R3のA、R2のAで2x=g、Bで3x=g、Cで3x=2gを整数として満たすもの、巻戻りB/CでG=3dかつg>2d|next20/RESIDUAL.md|
|10 / K10|R3の巻戻りB/C、G=3d、d<g<2d、r≤d+η+1|next20/RESIDUAL.md|
|11 / K11|残る巻戻りA/B/C、最小合法接触k_*=G+κでη≥κ、又はk_*≤r−1+max(g,l)|next20/RESIDUAL.md|
|12 / K12|R3巻戻りB/Cでl≥2d、又はBでd∈P_r、又はCでm−d∉P_r|next20/RESIDUAL.md|
|13 / K13|R2のC巻戻り、G=3d、d<g<2d、x=m−2d、P_r={0,x,t}|next20/RESIDUAL.md|
|14 / K14|低いC2形でΔ=D_i、i≥Δ+1又はw∉P_(r−i+1)、又は同層の鎖点wによるQ_A≤3d−Δ−r+i−2|next20/RESIDUAL.md|
|15 / K15|低いC2形でrho=r。原文§4のP1等式もあればrho=min(r,p-d+1)。[L>e and 2r+L-rho>=3d+1] or [Delta not in D_min(h,r) and L<=g+d+r-rho-1]。|next20/LOW_C2_ROOT_GATE.md|
|16 / K16|低いC2形でΔ∉D_min(h,r)、又はd≥3Δ（同値に3m≥14d）|next20/RESIDUAL.md|
|17 / K17|R2-Bの巻戻りのP_1、η≥0、d∈P_r|next20/RESIDUAL.md|
|18 / K18|R2-Bのd∉P_rでr≤d+η+1、又はr+L≥3d+1|next20/RESIDUAL.md|
|19 / K19|R2-Bのd∉P_rで、元のd又は2dがD∪T|next20/RESIDUAL.md|
|20 / K20|R2-Bで元のd,2d∈E、c=p−d+1、dの実周期s_dがc+s_d+1+A_0≤m|next20/RESIDUAL.md|
|21 / K21|前段のK18/K20等を外れたR2-BのE二点が異なる周期、又は同じ周期でs−b≤g−c−1、又はφ^b(2d)≠4d|next20/RESIDUAL.md|
|22 / K22|同じ残余のR2-Bの同周期三点鎖でc+2b≤2d−2Δ−1。d≤3Δ+11なら残余の上限から自動で成立|next20/RESIDUAL.md|
|23 / K23|R2-B巻戻り、η≥0|next20/RESIDUAL.md|
|24 / K24|R3-B巻戻り、η≥0|next20/RESIDUAL.md|
|25 / K25|R3-C巻戻り、η≥0|next20/RESIDUAL.md|
|26 / K26|数値条件内R2-Aで元のd又は2dがD∪T|next20/RESIDUAL.md|
|27 / K27|数値条件内R2-Aでr≥g又はp≤r−1、又はr≤η+θ+1、又はL>eかつr+L≥2d−θ+1|next20/RESIDUAL.md|
|28 / K28|残るR2-AのE二点でc+s+1≤g、同周期でc+α+1≤g、同周期でm+c+s+β+Δ+1≤2m、又はH∈{t_E,2t_E}でφ^H(d)≠3dかつm+c+H+d+Δ+1≤2m|next20/RESIDUAL.md|
|29 / S_SHORT|r=l<L and s=(short_root-long_root mod m)<=m/2。|next19/SHORT_ROOT_COMPLETE.md|
|30 / S_ARC|r=l<L, s>m/2。短鎖根原点でg=m-s, P_r={0,x,t}, max(x,t)<=2g。|next19/OPPOSITE_SHORT_ARC.md; next19/AP_GATE_DEFICIT_COUNT.md; next20/C1_EXTENDED.md; next20/C2_COMPLETE.md|
|31 / L_RHO_UP|rho<=max(max(2,g),r+l-1) or dist_Gamma(P1,{B:&#124;B&#124;<=1})<=m+l-1 or exists first-shrinking prefix e_eta from P1, t=&#124;e_eta&#124;, endpoint B: t+U(B)<=2m-1。|next16/PROOF.md §P0,UP; next19/WEIGHTED_PAIR.md §4|
|32 / L_M2|K_T=max_{p in E} min_{q in T}(p-q mod m)。exists v in[0,m-1], z in E: (P1-v)\T={z} and 2L+K_T+v+1<=2m。|next16/PROOF.md §M2|
|33 / L_WEIGHTED_EARLY|exists j in[1,r], k in[0,m-1]: (P_j-k) cap D=empty, &#124;(P_j-k) cap T&#124;=1, and j+k<=min(m-A_E+2l-2r,m+1-2L)。2(l+L)>mならj+k<=m+1-2Lだけでもよい。|next19/WEIGHTED_EARLY.md|
|34 / L_COUNT|S=l+L>2r, m>=L+A_E, A_E<=2(S-r)。[exists k:d_k=0,t_k>=2] or [4l+2L+beta+sigma>=7r+1+floor(A_E/2)]。beta=sum_{d_k>0}(2d_k-t_k), N1=3(S-2r)+beta, k0=min{k:d_k=0,t_k=1}, sigma=m-N1-k0。後枝は安全な二点接触なしのときだけ定義する。|next19/CONTACT_COUNT_CORRECTED.md; next19/ALL_INTERVAL_RIGIDITY.md|
|35 / L_GEOMETRY|G_geo<=2m。f_geo(B)=min_s[s+h_s+A_E*1_{&#124;(B-s)cap T&#124;=1}] on (B-s)cap D=empty,(B-s)cap T nonempty, h_s=max depth on T contact。F_geo=max_{B in choose(E,2)} f_geo(B)。G_geo=min_k[1+k+h_k+tail_t] on safe T contact of P1; tail_1=F_geo,tail_2=A_E,tail_3=0。|next19/R3_SMALL_RADIUS.md §3|
|36 / L_RANKED|G_rank<=2m。G_geoのFをF_rankへ置換する。f_rank(B)=min(f_geo(B),Phi(B)); F_rank=max_{B in choose(E,2)} f_rank(B)。Phiは全候補で同じ逆a^Lを使う残点ごとの費用c_z=min(k+L)を昇順c_i、Eのtau値を降順b_iとしてmin_i(c_i+b_i)。候補なしはinfinity。|next19/RANKED_PAIR_ENVELOPE.md §1; next19/R3_SMALL_RADIUS.md §3|
|37 / L_SMALL_RADIUS|r in {2,3} and A_E<=L。|next19/R2_SMALL_RADIUS.md; next19/R3_SMALL_RADIUS.md|
|38 / L_INTERVAL|Tが一つの巡回連続区間で、その直前の点がE。|next19/INTERVAL_CONTACT.md|
|39 / L_ONE_VACANCY|S>2r and A_E=m-l-1。均衡はK2。|next19/ONE_VACANCY_COMPLETE.md|
|40 / L_DEFECT|A_E>L, t=m-A_E-l>=1。exists z in E with tau(z)=A_E。I_z=(z,z+S+t], H_z=I_z\T, h_D=&#124;H_z cap D&#124;,h_E=&#124;H_z cap E&#124;。q_D>h_D+floor((h_E+1)/2)。|next19/DEFECT_EXIT.md|
|41 / L_DEFICIT|exists legal e_eta:{special0}->B subset E,&#124;B&#124;=3,C_eta=&#124;e_eta&#124;, distinct z,v in B。alpha=tau(z)>L,delta=A_E-alpha,t_z=m-alpha-l>=1,g_z=(z-v mod m) in[1,S-r-t_z-1]。C_eta+delta<=2l-r+1 if L>l, <=2l-r if L=l。|next19/DEFICIT_WINDOW.md|
|42 / L_OVERLAP|L_DEFICITと同じ到達/alpha/t_zを仮定するが、その距離/費用不等式は置かない。z原点、v=m-g_z、第三点u。N=S+t_z,H=[1,N]\T,J=[g_z+1,N]。F=(H union(H+g_z) union{d-u mod m:d in D}) cap J, q=r+2t_z-&#124;F&#124;。g_z<=S-r-t_z+q-1 and C_eta+delta<=2l-r+q。|next19/OVERLAP_WINDOW.md|
|43 / L_ORBIT|exists d0&#124;m, j in[1,r],t0=m/d0。M_T=sum_{p in P_j}&#124;T cap(p+d0 Z_m)&#124;,M_D=sum_{p in P_j}&#124;D cap(p+d0 Z_m)&#124;,Delta0=M_T-M_D-t0>=1。d0*Delta0>=j+L-(m-A_E)。|next19/ORBIT_DENSITY_CONTACT.md|
|44 / L_REVERSE|二鎖ともCの連続区間で根からの深さが増すたび座標が1減る。l>r or q_D>=2。|next19/REVERSE_CHAIN_CONTACT.md|
|45 / L_REVERSE_TAIL|2<=r<=l<L。長鎖一区間、根がC順最後、末尾r+1点がその区間の逆順列の同じ添字と一致、q_D>=q_short+1。長鎖根原点の補区間[1,M],M=m-Lでmu=min(min(T_short)-1,M-max(T_short))>=0。[(L-l)+mu+1>=r] or [L-l>=max(1,r-2)] or [mu>=1 and ((L-l)+mu+2>=r or EqMargin)]。EqMargin: T_short=[mu+1,mu+l],depth(u)=u-mu,M in E。|next19/TWO_ROOT_REVERSE_CONTACT.md; next19/SINGLETON_EQUALITY_REVERSE.md; next19/MARGIN_EQUALITY_REVERSE.md|
|46 / L_Y_PERIODIC|m=3t0 and exists h:Y=H union{x}={h,h+t0,h+2t0}。全体の同期可能性を使用。|next19/PERIODIC_Y.md|


L_COUNTはP=P_1に対する全回転のt_k,d_kを数える。安全な二点以上接触がある枝ではk₀,σを使わない。
L_GEOMETRY/L_RANKEDのfの最小とFの最大の対象は原文どおりであり、到達可能性のBFSではない。
L_DEFICIT/L_OVERLAPの到達は合法な逆操作の証人条件をそのまま保持した。固定rの成功標本から到達を保証しない。
L_REVERSE_TAILのμは位置の余裕であり、根費用のηとは別記号。EqMarginはMARGIN_EQUALITY_REVERSEの等号配置で、μ≥1の下で費用窓を必要としない。

## 条件を式へ移す限界

Γの距離とEEEへの到達の一部は、原文がもともと「その証人が存在するなら」と述べる条件である。
これをr,l,L,eと根間隔だけの不等式へ同値に直せる証明はないため、存在量化の判定式のまま残した。
したがって46条件の所属を新たなBFS等なしで高速に全自動判定できる、という成果ではない。
差集合の定義に必要な条件式はすべて保持し、未分類の十分条件は残していない。
到達の前提を外して一般性を強めたり、明示されていない無限の論理的閉包を「全既存条件」に含めたりもしない。
