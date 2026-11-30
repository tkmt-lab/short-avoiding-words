# 三点前像の枝の2n−2上界：部分定理の候補と残り

> 公開用証拠版（11月6日版を12月候補で改訂）。以下は2026-11-02〜05当時の数学的記録であり、当時の未完・候補・検査範囲を記す。原記録と編集後の対応は配布一式の SOURCE-EDITION.json に固定する。

入力はcommit `1d5c590d1a50d651d8d1e17f9cb8214617d6dfca`。next9〜22の既存結果を接続した点検用の候補である。
本稿では新しい計算・個別場合・独立レビューを追加していない。各段の点検状況は§7。
**一般O3は未完、一般のOPENの型の数は1。残りが空であることは主張しない。**

## 1. 対象と記号

完全決定性有限オートマトンA=(Q,{a,b})を考える。Q={*}⊔C、|C|=m、n=m+1とし、次をすべて仮定する。

1. bは*を固定し、C上で長さmの一巡となる。
2. rank(a)=n−2、a⁻¹(*)⊂Cは相異なる三点である。
3. Aは強連結かつ同期可能である。

語は左から右へ作用する。C上の差はbの巡回順のZ_mで読み、C内の座標0と特別な状態*を区別する。
対象状態*の最短回避長を 𝒞_A(*)=min{|w|:*∉Qw} とする。回避語がなければ∞。

x=a(*)∈C、H=Q\Qa⊂Cは二点。非*の点のa入次数は0/1なので、aは次の形に分解する（next16/PROOF §S）。

- *を含む長さr+1の主周期（r≥1）。D_i=a^i(*)、1≤i≤r、D={D_1,…,D_r}、x=D_1。
- Hの二根から*へ入る、交わらない二本の鎖。長さを1≤l≤L、全点集合をTとする。
- E=C\(D∪T)上の追加周期。e=|E|≥0、a|Eは任意の置換σ。

m=r+l+L+e。鎖点pの根からの深さをh(p)とする。P_j=(a^j)⁻¹(*)、1≤j≤min(r,l)はCの三点である。
Hの短長間隔をg≤G（g+G=m）、T_h={p∈T:h(p)≤h}、D_h={D_1,…,D_min(h,r)}とする。

m=3では{*},Cの二ブロックがaで交換されbで保存されるため同期不能。上の対象ではm≥4である。
この除外を、同期性なしのm=3への上界と読み替えない。

## 2. 部分定理と残りの一つの式

O3の広い構造域を

Ω={Aが§1の仮定を満たし、r≥2、l≥2、e≥2}

とする。旧文書のO3はこの中から先行条件を引いた域を指す場合もある。本稿の集合式では母集合Ωを先に固定する。
§4の46判定式をΠ_i、§5の四条件をJ_E,J_BAND,J_V,J_RELAY、§6の同周期条件をT_22とする。各判定式は、その節の全前提を含む。

**本稿で結果を全て接続した後の残り**を、次の一つの論理式で定義する。

\[
\boxed{
\mathcal R_{\mathrm{new}}^{(23)}
=\left\{A\in\Omega:\quad
m\ge14\ \land\ \bigwedge_{i=1}^{46}\neg\Pi_i(A)
\ \land\neg J_E(A)\land\neg J_{\rm BAND}(A)
\land\neg J_V(A)\land\neg J_{\rm RELAY}(A)
\land\neg T_{22}(A)\right\}.
}
\]

**部分定理の候補。** §1を満たす三点の枝の全配置について、A∉𝓡_new^(23)なら

\[
\mathcal C_A(*)\le2m=2n-2.
\]

この結論は、O1/O2全体と、O3のうち式の残りを除く配置、および§3の先に閉じた域を接続したもの。
独立な点検が済んでいない依存候補も含むため、この接続だけで一般の定理が外部検証されたとはしない。

### 旧R_newとの版の違い

next21/RESIDUAL §5とnext22の報告でR_newと呼んだ集合は

\[
\mathcal R^{(21/22)}=\{A\in\Omega:\bigwedge_{i=1}^{46}\neg\Pi_i(A)
\land\neg J_E\land\neg J_{\rm BAND}\land\neg J_V\land\neg J_{\rm RELAY}\}.
\]

本稿では、next22で得たT_22と、その有限全数が覆うm≤13をさらに引き、
𝓡_new^(23)=𝓡^(21/22)∩{m≥14}∩¬T_22 と明記した。元文書が既にこの版へ改名していたとは扱わない。
従って、旧R_newを除く全配置への部分定理は、この主張の直ちの帰結でもある。

J(a)（next22/JOINT_COST）は、全残余で2m以下になる上界が未証明の補助量である。
元報告の扱いを保ち、この集合式へ新しい一般閉鎖条件として加えていない。
また「全既存条件」は固定された明示的な十分条件の和集合を指し、今後導ける無限の論理的帰結の閉包を意味しない。

## 3. 三点の枝全体への接続

構造分解により、次の表は§1の全対象を尽くす。重なる条件は上から順に読む。
P_1=H∪{x}をP=Yと略す。この等式はr=l=L=1と同値である。

|域|2m上界に使う既存の段|点検の境界|
|---|---|---|
|P=Y|next19/PY_COMPLETE：非等差、非周期等差、周期三を接続|全体のcheck-6〜10はない|
|P≠Y、e=0|next16/PROOF §E0（A2/BALを使用）|既存候補。check-6〜10の全体PASSではない|
|P≠Y、e=1|同 §E1（ROOT等を使用）|同上|
|e≥2、r≥2、l=1|同 §A1|同上|
|e≥2、r=1、l=1、L≥2（O1の広い構造域）|next17/O1_GENERAL、PROOF、NO_DOUBLE_CONTACT|check-6の一般の対象|
|e≥2、r=1、2≤l≤L（O2の広い構造域）|next18/PROOF|check-7の一般の対象|
|e≥2、r≥2、2≤l≤L（Ω）|Π_i、四条件、T_22、有限m≤13を接続|§7と§8の範囲に限定|

最後のΩで、A∉𝓡_new^(23)を使う。
Π_iのどれかが真ならその元の候補、四条件のどれかが真ならnext21の候補、T_22ならnext22の候補を用いる。
それらがすべて偽でm≤13ならA∈𝓡^(21/22)⊂U=Ω\(Π_1∪Π_2∪Π_3)なので、§8の有限全数を適用できる。
これで式の外側を覆う。式の内部の空性は、この場合分けからは従わない。

## 4. 既存46判定式の正確な読み方

この節はnext21/CONDITION_CATALOGとCONDITIONSの固定版を本稿へ移したもの。原収集の入力は632dddae1、現在の固定は1d5c590d1。
各行の右辺にΩと以下の共通文脈を論理積で付けたものをΠ_iとする。存在条件の量化や、元の科学的前提を省かない。
source列の文書はinputs/frozenに固定し、版・blob・sha/bytesはINPUTS.json。含有の対応は固定next21/INCLUSIONSとCLAIM_REGISTRY。

τ(z)=min_(p∈T)(h(p)+(z−p mod m))、A_E=max_(z∈E)τ(z)。τは重み付き一点構成の費用で、最短長の定義ではない。
A₀=min(G,m−l)、M=l+L−r、Q₀=max(floor(A₀/2),A₀−M)、η=g+l−r−Q₀−2。
表のA/QはK系ではA₀/Q₀。L系の実E費用A_Eと混同しない。

Γの頂点はCの三点以下の集合B、辺はB→B−1、及びx∉BのときのB→(a|_(C\P_1))⁻¹(B\H)。各辺1文字。
ρはP_1から初めて二点以下へ縮むまでの距離。UPの費用は、λ(z)=1+min_(h∈H)(z−h mod m)、λ_max=max_(z∈C\P_1)λ(z)を使い、
U(∅)=0、U({z})=λ(z)、二点Bには min_(k合法な根接触)(k+1+1_(B−k≠H)λ_max) とする。

φ=(a|E)⁻¹。逆操作の証人eηを*から数えるとき、最初の逆aも費用Cηへ含む。P_jからの語には最初のj文字を含む。
回転は原則0..m−1の整数、逆aの深さは正の整数。ただしE周期sや到達列の長さは回転の範囲へ制限しない。
表のcは位相文書の略記p−d+1であり、主周期長r+1ではない。LOWのrhoはρとは別の接頭費用で、下の定義を使う。

q_DはDの巡回連続成分数、q_shortは短鎖集合の成分数。S=l+L。
L_RHO_UP/L_M2/L_Y_PERIODIC以外のL系は、元のr≤l、S>2rの文脈で使う。均衡域とl<rはΠ_1/Π_2で覆われる。

### R2/R3と局所表の定義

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

### 判定式（順序固定）

以下の式にΩと上の文脈を論理積で付けたものをΠ_iとする（固定原文のPred_iに対応）。論理和の優先順位は角括弧を優先する。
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


L_DEFICIT/L_OVERLAPの到達は合法な逆操作の証人条件をそのまま保持した。固定rの成功標本から到達を保証しない。
L_REVERSE_TAILのμは位置の余裕であり、根費用のηとは別記号。EqMarginはMARGIN_EQUALITY_REVERSEの等号配置で、μ≥1の下で費用窓を必要としない。


L_COUNTのt_k,d_kはP_1−kのT/D接触数。安全な二点以上接触の枝ではk₀,σを使わない。
L_GEOMETRYは全Dを避けTへ触れる回転と実接触深さを使う。f_geoの最大F_geoはE二点、G_geoはP_1の接触から一残点ならA_E、二残点ならF_geoを足す。
L_RANKEDは同じ幾何費用と、全候補で逆a^Lを共通に使う残点の単射性から得るΦとの最小を使う。異なる残点zごとの最小接頭費用c_zを昇順c_i、Eのτを降順b_iとし、Φ=min_i(c_i+b_i)。同じzを重複して数えない。

Γ距離やEEEへの合法な到達は、原文の存在量化のまま残した。r,l,L,eだけのscalar不等式へ同値変形したと主張しない。
表の「前段の外」は、元の先行費用/成分条件の否定を含む制限である。前提を取り外す語ではない。
全46条件の所属を新しく計算したり、表の略記から新しい全称性を加えたりしていない。

## 5. next21の四条件

K_old=⋃_(i=1)^46 Π_i、R_old=Ω\K_old、B_A=R_old∩{η≥0}とする。
B_Aは、next20/RESIDUALとnext21/INCLUSIONSの帰着によって数値R2-AのE二点へ限られる。
これは抽象必要条件だけで実DFAの存在をいうものではない。

B_Aでは短鎖根0・長鎖根g、G=2d、d<g<2d、m=4d−Δ、Δ=2d−g、x=m−d、
P_1={p,p−d,p+g}、Δ<p<g、p≠d、P_r={0,x,m−θ}、1≤θ<Δ。
r=l<L、r<g、p≥r、r≥η+θ+2、r+L≤2d−1、r≤d−1、d,2d∈E。
L>eならr+L≤2d−θ。c=p−d+1。sはdの実E周期、同周期ならβはd→2dの位相、α=s−β。
これらの必要条件に加えてR_oldであることを保つ。数値と位置の表だけをB_Aの定義にしない。

四条件を、次の全前提付きの判定式とする。

|条件|式|既存の結論の要点|
|---|---|---|
|J_E|r≤l、L>r、ある1≤j≤rと0≤k<mについて、(P_j−k)∩H≠∅、x∉P_j−k、j+k+1+F_E≤2m。F_E=m−l+r+max(floor(A_E/2),A_E−(l+L−r))|最初の根の後の任意C二点にも、逆a^Lの後の残点がEであることを使う。初めから一点なら任意C一点の上界を使う|
|J_BAND|B_AかつΔ≤2θ|全C一点上界2d−θと、T*の2r+1点への直接/中継の両費用を払う|
|J_V|B_A、dと2dが同じE周期、φ^β(d)=2d、φ^β(2d)≠3d、c+β+d+Δ+1≤m|v位相から合法な根接触と一点消去。β≤s/2なら費用は自動|
|J_RELAY|B_A、同じ周期・位相、φ^β(2d)=3d、c+2β+d+Δ+1≤m|阻害時にもう一つの根を使う中継。費用条件は一般に自動でない|

どの条件も、該当する幾何や存在する周期の全前提を満たさない場合は偽とする。
F_EのA_Eを、任意C一点の上界へそのまま代入してはいない。個々の実語と一般の費用式は固定原文にある。

## 6. next22の同周期条件T_22

T_22はB_Aの下で、次をすべて満たすこととする。

\[
\begin{gathered}
r=l<L,\quad m=4d-\Delta=2r+L+e,\quad g=2d-\Delta,\quad x=m-d,\\
1\le\theta<\Delta<d,\quad P_r=\{0,x,m-\theta\},\quad
h(m-\theta)=L-r+1,\\
L-r\le\Delta-\theta,\quad L\ge\Delta+2,\\
z=d-\Delta+\theta\in E,\quad z+d\in E,\quad
\operatorname{Orb}_{\phi}(z)=\operatorname{Orb}_{\phi}(z+d).
\end{gathered}
\]

このとき真のP_rからの逆操作a^r b^(2d−θ)で{g,z,z+d}へ来る。
同じE周期sを一周して根gを消し、θ回転でz+dを根へ、合法な逆a一文字の後の一点を2d−θ以内で消す。
費用はr+4d−θ+s+1≤2m−(r+L+θ−Δ−1)<2m。
この一般rの候補を、次節の未点検という状態のまま接続する。

z,z+dがD/Tにある部分、又は別周期の全体をこの条件で覆わない。
別周期で片方だけ戻すと、他方が阻害点へ来る対照例が既存保存物にある。構成の不合法又は上界超過は、最短回避長の反例ではない。

## 7. 依存文書・版と既存の点検

以下の文書はすべて入力1d5c590d1から固定したもの。「版」はそのcommitのtreeでの最終変更commitの短縮名で、入力に含まれる内容のsha/bytes/blobはINPUTS.jsonを正本とする。
点検報告に記載された入力との37のsource対応はbytesが一致した（REVIEW_SOURCE_MATCHES.json）。同じbytesであることは点検の範囲を拡張しない。

check-6〜10は、既存の散文点検・別実装の報告として扱う。証明を白紙から独立に導出したこと、盲検、全形式化と同じ意味ではない。
本稿の組合せ全体と未点検の段に、新しい独立レビューを行ったことにはならない。

|段・範囲|文書と版|check-6〜10の有無と範囲|
|---|---|---|
|構造・Γ・e=0/1・短鎖1・旧候補：next9〜15をnext16に集約|[next16/PROOF.md](../next16/PROOF.md) @aef1e10c7|check-6〜10によるこの全体の点検なし。check-7が定義参照したことを各段のPASSへ広げない。|
|O1全体：r=1,l=1,L≥2,e≥2|[next17/O1_GENERAL.md](../next17/O1_GENERAL.md) @d54d4e7b6<br>[next17/PROOF.md](../next17/PROOF.md) @d54d4e7b6<br>[next17/NO_DOUBLE_CONTACT.md](../next17/NO_DOUBLE_CONTACT.md) @d54d4e7b6|check-6：一般の任意n/σの散文点検と別実装。三入力のbytes一致。|
|O2全体：r=1,2≤l≤L,e≥2|[next18/PROOF.md](../next18/PROOF.md) @67c7cb24a|check-7：一般の任意n/σの散文点検と別実装。入力bytes一致。|
|P=Y：r=l=L=1|[next19/PY_COMPLETE.md](../next19/PY_COMPLETE.md) @cb8bfb513<br>[next19/PY_NONAP.md](../next19/PY_NONAP.md) @eef0f4b98<br>[next19/PERIODIC_PY.md](../next19/PERIODIC_PY.md) @cb8bfb513<br>[next16/PROOF.md](../next16/PROOF.md) @aef1e10c7|check-6〜10の該当する全体点検なし。|
|O3のl<rと均衡：Pi1/Pi2|[next19/WEIGHTED_PAIR.md](../next19/WEIGHTED_PAIR.md) @eef0f4b98<br>[next19/BALANCED_GENERAL.md](../next19/BALANCED_GENERAL.md) @ee329b194|check-6〜10の全体点検なし。|
|O3の密度と整数剛性：Pi3及びL_COUNT|[next19/GENERAL_EXTRA.md](../next19/GENERAL_EXTRA.md) @c25545bcf<br>[next19/CYCLOTOMIC_RIGIDITY.md](../next19/CYCLOTOMIC_RIGIDITY.md) @2d49981da<br>[next19/ALL_INTERVAL_RIGIDITY.md](../next19/ALL_INTERVAL_RIGIDITY.md) @5ceca3884<br>[next19/CONTACT_COUNT_CORRECTED.md](../next19/CONTACT_COUNT_CORRECTED.md) @5ceca3884|check-6〜10のこれら全体の点検なし。|
|接触・実費用・幾何・EEE・逆順条件：Pi4〜8とL系の対応する十分条件|[next21/CONDITION_CATALOG.md](../next21/CONDITION_CATALOG.md) @e498f11ef<br>[next21/CLAIM_REGISTRY.json](../next21/CLAIM_REGISTRY.json) @5ae085576|check-8はDEPTH_CONTACT等の限定帰着/有限点検。これら全条件の一般証明の点検ではない。|
|局所根障害と帰着：Pi6,Pi9〜13等|[next20/ROOT_OBSTRUCTIONS.md](../next20/ROOT_OBSTRUCTIONS.md) @6a6c0b9ce<br>[next20/ROOT_OBSTRUCTION_REDUCTION.md](../next20/ROOT_OBSTRUCTION_REDUCTION.md) @488cd6c99<br>[next20/LATE_P1_CONTACT.md](../next20/LATE_P1_CONTACT.md) @2a3831977|check-6〜10の局所表全体の点検なし。C1/C2の個別帰着は下の範囲。|
|短い向き：S_SHORTとその先行F1/F2|[next19/SHORT_ROOT_COMPLETE.md](../next19/SHORT_ROOT_COMPLETE.md) @d25e6f78f<br>[next19/F1_COMPLETE.md](../next19/F1_COMPLETE.md) @d25e6f78f<br>[next19/F2_COMPLETE.md](../next19/F2_COMPLETE.md) @3fae07979|check-9はF2の指定依存範囲。S_SHORTの全依存の独立な点検ではない。|
|反対向き短弧・AP：S_ARCの局所分類とAP部分|[next19/OPPOSITE_SHORT_ARC.md](../next19/OPPOSITE_SHORT_ARC.md) @087d08f1e<br>[next19/AP_GATE_DEFICIT_COUNT.md](../next19/AP_GATE_DEFICIT_COUNT.md) @a5b3c09f1|check-6〜10のこの結合全体の点検なし。C1/C2は次行。|
|一般C2と拡張C1：S_ARCのC1/C2、Pi13|[next20/C2_COMPLETE.md](../next20/C2_COMPLETE.md) @7b707f365<br>[next20/C1_EXTENDED.md](../next20/C1_EXTENDED.md) @488cd6c99|check-9：指定一般C2と二点/密度等。check-10：C1_EXTENDEDの4d<m<6dのC1形。|
|旧C2の有限部分：r2/3、最短長鎖等|[next19/C2_R2_COMPLETE.md](../next19/C2_R2_COMPLETE.md) @e814b206f<br>[next19/C2_R3_COMPLETE.md](../next19/C2_R3_COMPLETE.md) @c15c8f3cd<br>[next19/C2_BOUNDARY.md](../next19/C2_BOUNDARY.md) @5ad42d6e6<br>[next19/C2_MINIMAL_LONG.md](../next19/C2_MINIMAL_LONG.md) @5ad42d6e6|check-8：有限列挙/標本PASS、先行補題全体は未完。check-9がm16の120960幾何を別に確認。新一般C2はこの有限補題に依存しない。|
|LOW：Pi14〜16|[next20/LOW_C2_ROOT_GATE.md](../next20/LOW_C2_ROOT_GATE.md) @11d2478d3<br>[next20/LOW_C2_COMPLEMENT.md](../next20/LOW_C2_COMPLEMENT.md) @b2153f406|check-10：記載された早いDの十分条件、Δが早いD外、d≥3Δの帯に限定。|
|数値R2-B：Pi17〜23|[next20/JOINT_B_CONTACT.md](../next20/JOINT_B_CONTACT.md) @1526632f3<br>[next20/VIRTUAL_B_COMPONENTS.md](../next20/VIRTUAL_B_COMPONENTS.md) @30e19ef87<br>[next20/EE_PHASE.md](../next20/EE_PHASE.md) @30e19ef87<br>[next20/B_NUMERIC_COMPLETE.md](../next20/B_NUMERIC_COMPLETE.md) @a3645ab95|check-10：η≥0の指定範囲。VIRTUAL単独はE/Eの条件付き、全BはB_NUMERIC_COMPLETEとの接続。|
|数値R3-B/C：Pi24/Pi25|[next20/R3_B_NUMERIC.md](../next20/R3_B_NUMERIC.md) @81341465a<br>[next20/R3_C_NUMERIC.md](../next20/R3_C_NUMERIC.md) @dc8f3eba4|check-10：不等長・η≥0の指定根ラベルの文書。η<0又は次の根交換補足の点検ではない。|
|R2-A成分と旧周期窓：Pi26〜28|[next20/R2_A_COMPONENTS.md](../next20/R2_A_COMPONENTS.md) @0a6e459e1|check-6〜10の対象外。|
|条件の包含と根割当て：Pi1〜46の原文対応、R3両向き|[next21/INCLUSIONS.md](../next21/INCLUSIONS.md) @5ae085576<br>[next21/ROOT_LABELS.md](../next21/ROOT_LABELS.md) @5ae085576|check-6〜10の対象外。根交換32写像は同一の作成者の固定検算。|
|実E費用・帯・位相：J_E/J_BAND/J_V/J_RELAY|[next21/E_TAIL_PAIR.md](../next21/E_TAIL_PAIR.md) @e498f11ef<br>[next21/R2_A_HALF_BAND.md](../next21/R2_A_HALF_BAND.md) @e498f11ef<br>[next21/EE_PHASE_GATE.md](../next21/EE_PHASE_GATE.md) @e498f11ef|check-6〜10の対象外。同一の作成者の固定検算/算術のみ。|
|真のP_r同周期：T22|[next22/TRUE_PR.md](../next22/TRUE_PR.md) @b53ccccdc|check-6〜10の対象外。一般rの散文候補、同一の作成者の固定3語と不合法対照。|
|通算量：J(a)を一般閉鎖条件へは未採用|[next22/JOINT_COST.md](../next22/JOINT_COST.md) @b53ccccdc|check-6〜10の対象外。一般の全称上界は未証明。|
|有限m≤13：F13、R21を含むUの有限不在|[next22/FINITE_RESULT.md](../next22/FINITE_RESULT.md) @b53ccccdc<br>[next22/results/exhaustive-aggregate.json](../next22/results/exhaustive-aggregate.json) @b53ccccdc|check-6〜10の対象外。同一の作成者のm9別生成/前向き全数と各最大値確認。|

check-8のPASSは、指定された有限列挙/標本と、先行補題を前提にした帰着の点検であり、一般O3又は前提全体の無条件PASSではない。
check-9の一般C2は新しい短い場合分けの指定範囲を点検したもので、すべてのnext19候補を認証するものではない。
check-10の対象は8文書と記載された依存で、R2-A、η<0全体、next21の根交換/包含整理、next21/22の新候補は対象外。

### 7.1 接触・実費用・幾何・EEE・逆順条件の原文版

46条件の原文と版は[CONDITION_SOURCES.json](CONDITION_SOURCES.json)でも一対一に結んだ。上表でまとめたL系の直接の原文を以下に示す。点検報告の入力とのbytes対応がないことと、他の点検で依存として言及されたことを区別する。

|原文|最終変更commit|既存の点検との関係|
|---|---|---|
|[next16/PROOF.md](../next16/PROOF.md)|`aef1e10c7`|check-7の入力bytes対応あり（点検範囲は上表）|
|[next19/WEIGHTED_PAIR.md](../next19/WEIGHTED_PAIR.md)|`eef0f4b98`|check-6〜10の入力bytesとの直接対応なし。一般全体の点検済みとは扱わない|
|[next19/WEIGHTED_EARLY.md](../next19/WEIGHTED_EARLY.md)|`ac57f8f7d`|check-6〜10の入力bytesとの直接対応なし。一般全体の点検済みとは扱わない|
|[next19/CONTACT_COUNT_CORRECTED.md](../next19/CONTACT_COUNT_CORRECTED.md)|`5ceca3884`|check-6〜10の入力bytesとの直接対応なし。一般全体の点検済みとは扱わない|
|[next19/ALL_INTERVAL_RIGIDITY.md](../next19/ALL_INTERVAL_RIGIDITY.md)|`5ceca3884`|check-6〜10の入力bytesとの直接対応なし。一般全体の点検済みとは扱わない|
|[next19/R3_SMALL_RADIUS.md](../next19/R3_SMALL_RADIUS.md)|`6ee7ce40b`|check-6〜10の入力bytesとの直接対応なし。一般全体の点検済みとは扱わない|
|[next19/RANKED_PAIR_ENVELOPE.md](../next19/RANKED_PAIR_ENVELOPE.md)|`d793fa297`|check-6〜10の入力bytesとの直接対応なし。一般全体の点検済みとは扱わない|
|[next19/R2_SMALL_RADIUS.md](../next19/R2_SMALL_RADIUS.md)|`6ee7ce40b`|check-6〜10の入力bytesとの直接対応なし。一般全体の点検済みとは扱わない|
|[next19/INTERVAL_CONTACT.md](../next19/INTERVAL_CONTACT.md)|`ac57f8f7d`|check-6〜10の入力bytesとの直接対応なし。一般全体の点検済みとは扱わない|
|[next19/ONE_VACANCY_COMPLETE.md](../next19/ONE_VACANCY_COMPLETE.md)|`819c1b884`|check-6〜10の入力bytesとの直接対応なし。一般全体の点検済みとは扱わない|
|[next19/DEFECT_EXIT.md](../next19/DEFECT_EXIT.md)|`c976a67f2`|check-6〜10の入力bytesとの直接対応なし。一般全体の点検済みとは扱わない|
|[next19/DEFICIT_WINDOW.md](../next19/DEFICIT_WINDOW.md)|`89d936b4a`|check-6〜10の入力bytesとの直接対応なし。一般全体の点検済みとは扱わない|
|[next19/OVERLAP_WINDOW.md](../next19/OVERLAP_WINDOW.md)|`ffb6f5bf7`|check-6〜10の入力bytesとの直接対応なし。一般全体の点検済みとは扱わない|
|[next19/ORBIT_DENSITY_CONTACT.md](../next19/ORBIT_DENSITY_CONTACT.md)|`28ecf45d5`|check-6〜10の入力bytesとの直接対応なし。一般全体の点検済みとは扱わない|
|[next19/REVERSE_CHAIN_CONTACT.md](../next19/REVERSE_CHAIN_CONTACT.md)|`1bbdea91e`|check-6〜10の入力bytesとの直接対応なし。一般全体の点検済みとは扱わない|
|[next19/TWO_ROOT_REVERSE_CONTACT.md](../next19/TWO_ROOT_REVERSE_CONTACT.md)|`e8888c3c1`|check-6〜10の入力bytesとの直接対応なし。一般全体の点検済みとは扱わない|
|[next19/SINGLETON_EQUALITY_REVERSE.md](../next19/SINGLETON_EQUALITY_REVERSE.md)|`09b7e78a2`|check-6〜10の入力bytesとの直接対応なし。一般全体の点検済みとは扱わない|
|[next19/MARGIN_EQUALITY_REVERSE.md](../next19/MARGIN_EQUALITY_REVERSE.md)|`96762117d`|check-6〜10の入力bytesとの直接対応なし。一般全体の点検済みとは扱わない|
|[next19/PERIODIC_Y.md](../next19/PERIODIC_Y.md)|`cb8bfb513`|check-6〜10の入力bytesとの直接対応なし。一般全体の点検済みとは扱わない|

### 7.2 next9〜15の原稿の版

next16/PROOFの定理表が接続する八原稿も、今回の入力commitから固定した。各原稿のbytesは、next16/INPUTSが保存した旧入力0ef357664のshaとも一致した。集約の来歴を結ぶ照合であり、八原稿全体のcheck-6〜10又は新しい証明点検ではない。

|原稿|最終変更commit|本稿での接続|
|---|---|---|
|[next10/PROOF.md](../next10/PROOF.md)|`eb3c08f6d`|next16/PROOFの定理表と上表の構造・Γ・既存候補|
|[next11/PROOF.md](../next11/PROOF.md)|`d94b2c0a7`|next16/PROOFの定理表と上表の構造・Γ・既存候補|
|[next12/PROOF.md](../next12/PROOF.md)|`dc9d724ef`|next16/PROOFの定理表と上表の構造・Γ・既存候補|
|[next13/PROOF.md](../next13/PROOF.md)|`4bbc4d559`|next16/PROOFの定理表と上表の構造・Γ・既存候補|
|[next14/PROOF.md](../next14/PROOF.md)|`b7a2207bc`|next16/PROOFの定理表と上表の構造・Γ・既存候補|
|[next15/PROOF.md](../next15/PROOF.md)|`c662e425b`|next16/PROOFの定理表と上表の構造・Γ・既存候補|
|[next9/REDUCTION.md](../next9/REDUCTION.md)|`afb128e9a`|next16/PROOFの定理表と上表の構造・Γ・既存候補|
|[next9/FAMILY.md](../next9/FAMILY.md)|`afb128e9a`|next16/PROOFの定理表と上表の構造・Γ・既存候補|

## 8. 有限の確認をどこに使うか

next22はU=Ω\(Π_1∪Π_2∪Π_3)のm≤13について、短鎖根をmへ巡回回転で正規化した全実DFAを列挙した。
R^(21/22)⊂Uなので、Uに2m超過がないことから、その有限範囲の旧R_newにも超過がない。
各DFAの46条件と四条件すべてへの所属を、この全数で計算したわけではない。

|m|r|l|L|e|正規化した全写像|最短回避長の最大|2m|
|---:|---:|---:|---:|---:|---:|---:|---:|
|10|2|2|3|3|362880|14|20|
|11|2|2|3|4|3628800|14|22|
|12|2|2|3|5|39916800|16|24|
|12|2|2|4|4|39916800|17|24|
|13|2|2|3|6|479001600|17|26|
|13|2|2|4|5|479001600|18|26|
|13|3|3|4|3|479001600|17|26|

合計1,520,830,080写像、60単位、2m超過0。各行(m−1)!、分割の完全被覆・互いに素性・histogramの和を既存保存物で確認済み。
C++では全件で三点逆前像Γの整数BFSを用いた。別に書いたPythonの成分別生成と全状態前向き部分集合BFSの全件照合は、対照m9の40,320写像に限る。
対象60単位の最大値の実配列には、Pythonで構造/rank/E閉包/強連結/状態対同期性、前向き最短長と実語の前向き/逆前像を確認した。
全対象の二重全数、別agentの独立レビュー又は一般mの証明ではない。本稿でこれらを再実行していない。

現在の数値R2-A残余にはΔ≥2θ+1≥3とη≥0からd≥Δ+2が必要で、m=4d−Δ≥17。
r<lの構造R3でΠ_3を外れるならm≥4l+2L−3r+2≥3r+8≥14。
従って表はすべてl=rのR2で、r=3の行を構造入口R3と混同しない。残り式のm≥14は有限確認の範囲だけを引いたものである。

## 9. 残りを閉じるために必要なこと

R_new^(23)が空であるとは確認できていない。残る数値R2-AのD/T・異周期と、η<0の一般配置には、安全な根接触までの距離、同じaが決めるEの周期と位相、根を消した後の実際の一点費用を一緒に抑え、常に2m以内の選択が一つあることを示す一般補題が必要である。有限の不在や一つの構成の上界超過はその結合の代わりにならず、本稿の部分定理を三点の枝全体の完成へ広げない。
