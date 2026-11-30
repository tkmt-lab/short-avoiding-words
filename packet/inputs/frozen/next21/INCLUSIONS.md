# 固定した既存条件を含める関係

> 公開用証拠版（11月6日版を12月候補で改訂）。以下は2026-11-02〜05当時の数学的記録であり、当時の未完・候補・検査範囲を記す。原記録と編集後の対応は配布一式の SOURCE-EDITION.json に固定する。

対象は入力commit `632dddae1fe83df6a38789f4ec00f6d426dc7b38` の next9〜20 の明示された十分条件である。
一般O3は未完、一般OPEN1。本書は条件の整理であり、既存候補の新しい独立点検ではない。
記号・判定式は [CONDITION_CATALOG.md](CONDITION_CATALOG.md)、各文書の分類と原文hashは `CLAIM_REGISTRY.json` と `INPUTS.json`。
以下の原文名はすべて `inputs/frozen/` 内の固定本文を指す。

## 1. next9〜18の統合と、O3の外

next16/PROOFの定理表はnext9〜15の原稿を節ごとに接続している。
O3の母集合Ωは r≥2、l≥2、e≥2 なので、A1/A3/YCON/YAP、P=Yの族、E0/E1、c=2を仮定するnext17/18のO1/O2はΩと交わらない。
P2と一点消去は補助上界であり、それだけでは全DFAの2m条件にならない。
P0/UPの全体への適用は `L_RHO_UP`、M2は `L_M2` に残す。UPの到達証人の存在を、新しいBFSで調べたことにはしない。

A2のΩ内の条件は 3(r+e)<m。m=r+l+L+eから 2e<l+L−2r となる。
r≤lなら e<(l+L−2r)/2≤3l+L−4r+1 であり、最後の差の二倍は 5l+L−6r+2≥2。
従ってA2はK3に含まれる。r>lならK1に含まれる。
B1とF1〜3のO3部分はM2を満たす配置の具体化である。Gの族はP=YでO3外であり、貪欲法の失敗を追加の十分条件にしない。

next17/inputs/PROOFとnext16/PROOFの差はYCONのm≥4の補足であり、同期可能なΩには影響しない。
原文の複製はsha一致するcanonical本文に結ぶ。shaが一致しないcheck報告は点検記録、対象範囲を記した資料も含め、追加の科学的条件ではない。
INTERIM84文書はすべてcanonical本文への参照を持つ。同じ候補の再掲を別の条件・成果へ数えない。

## 2. 均衡、密度、短い向きと反対向きの弧

ADJACENT_BOUNDARY、ALL_THREE_PATHS、BALANCED_*、BOUNDARY_COUPLING_R2、GENERAL_BOUNDARY、NONTHREE_ROOTSの全体結論はr=l=LのK2に入る。
GENERAL_EXTRA、UNBALANCED_DENSITY、DENSITY_BOUNDARY/EQUALITY/EQUAL_CHAINS、ONE/TWO_GAP_EXTRA、EQUAL_EXTRA_REDUCTIONの2m結論はK3。
整数畳み込み・剛性の補題は、全体へ適用した費用条件K3又はL_COUNTに結ぶ。
CONTACT_COUNT_CORRECTEDは実際のβ+σの式をL_COUNTに残す。ALL_INTERVAL_RIGIDITY/AP_CONTACT_COUNTのβ+σ≥1から得る一文字改善も同じ式の内側である。

r=l<Lで、長鎖根から短鎖根への正の距離s≤m/2ならSHORT_ROOT_COMPLETEがF1/F2とその各段をまとめて覆う（S_SHORT）。
s>m/2では短鎖根0、長鎖根g=m−s、P_r={0,x,t}とする。
max(x,t)≤2gのとき、OPPOSITE_SHORT_ARCの局所分類は、早い根接触、二根同時接触、AP、B、C1、C2を尽くす。
APの費用はAP_GATE_DEFICIT_COUNT、C1はC1_COMPLETE/C1_EXTENDED、C2はnext20/C2_COMPLETEをつなぐ。これがS_ARC全体である。
C2_BOUNDARY/D_RANK/E_IMAGE/MINIMAL_LONG/Q1/R2_COMPLETE/R3_COMPLETEと、next20のC2関連の早い接触・切替・順位の部分はこの内側。

AP_ROOT_RELAY/AP_GATE_PAIR_COUNT/AP_GATE_DEFICIT_COUNT/R4_AP_CRITICAL_FINITEの全体条件を正規化すると、根0/2d、x=d、P_r={d,2d,3d}、3d<m<5dとなる。
元の根0が長鎖、根2dが短鎖なので、m≥4dならs=2d≤m/2でS_SHORT。
m<4dなら短鎖根2dを原点へ移し、長鎖根m−2d=g、P'_r={m−d,0,d}となる。
max(m−d,d)=m−d≤2(m−2d)はm≥3dによる。従ってS_ARCに入る。
境界m=4dはS_SHORTに含める。

## 3. 根の余裕の三候補

A₀=min(G,m−l)、M=l+L−r、Q=max(floor(A₀/2),A₀−M)、η=g+l−r−Q−2とする。
η≥0なら、P_1の局所表外はK6、周期三はK8。
表内のR3-A/普通のB,C/大きいgの巻戻りはK9。残るR3-B/CはK24/K25で覆う。
根0/gに長短どちらの鎖が付くかでこの結論を狭めない理由と固定32写像の確認は [ROOT_LABELS.md](ROOT_LABELS.md)。
R2では短い向き/短い弧を先に除き、巻戻りCはK13、BはK23、AはK26〜28の条件が残る。
これはη<0の一般P_1をA/B/Cへ限定する論証ではない。

ASYMMETRIC_ROOT_GATEの条件 g+l−2r−1≥Q はη≥r−1と同値。
一方、数値R2-Aで既存の根接触窓を外れるにはr≥η+θ+2（θ≥1）が必要。
両者を同時には満たせないので、ASYMMETRIC_ROOT_GATEの全体は上の和集合に含まれる。

CHAIN_SLACK_ROOTSの条件はk=l−r≥1、G−g≤2kである。
m=r+l+L+e≥3r+2k+2より g=(m−(G−g))/2≥(3r+2)/2≥4。
A₀≤Gなので、Qのfloor枝には g+k−floor(A₀/2)≥g/2≥2。
線形枝には g+k−(A₀−M)≥g+k−G+M≥M−k=L≥2。
従ってη≥0。R3の全数値域に入り、上のK6/K8/K9/K24/K25に含まれる。
l=rで同じ条件を満たす部分は半周期根である。OPPOSITE_ROOTSもg=G、m≥3r+3からg≥5、η=g−2≥0。
この場合、R2-Aの巻戻りに必要なg<G=2dに反する。従ってこちらも既存和集合に含まれる。

## 4. 安全な二点以上の深さ接触

K4は、真のP_j、D_h回避、t≥2のT_h接触と j+k+h+(3−t)A₀≤2m の証人条件である。
点を全D外へ限定する既存候補は、当然D_hも避ける。
全Tに触れる場合の末尾は0、一点残る場合は任意C一点上界A₀≤m−lを使える。

DEPTH_CONTACT/LAYER_CONTACT/TWO_CONTACTはこの式そのもの又はh=Lの特例。
CORE_ORBIT_CONTACTとPROGRESSION_CORE_CONTACTは全三点Tの接触を作るため末尾0。
DISTRIBUTED_GAP_CONTACT、BLOCK_GAP_LAYER_CONTACT、CLUSTERED_GAP_LAYERSは、各本文の層と回転でj+k+h+(3−t)(m−l)≤2mを証明しており、A₀への置換で増えない。
TRANSLATION_BOUNDARY_CONTACT/EQUAL_COMPONENT_CONTACT/PREFIX_ROOT_CONTACTの正の全体結論も同じ真の層からの接触を作る。
NO_SAFE_T_CONTACT/TWO_INITIAL_ROTATIONS/ROOT_LONG_WINDOWの局所分類は、それ自体で全体2mを追加せず、適用時のK2/K4/K5へ結ぶ。
ORBIT_DENSITY_CONTACTは任意C一点ではなく実際のE上のA_Eを使うため、K4に含むとは断言せずL_ORBITを別に残す。

## 5. 一点費用、EEEへの到達、逆向きの鎖

WEIGHTED_PAIRのl<rはK1。早い初回縮小ρ≤r+l−1と一点以下への距離条件はL_RHO_UPに残す。
EARLY_CONTACTはWEIGHTED_EARLYのd=m−A_E≥lによる条件に含まれる。2(l+L)>mの直接分岐もL_WEIGHTED_EARLYに明記する。
LAST_LAYER_ROOT_PAIRの二点上界2m−r−lは、strict上界m−r+A₀−1以上なので、全体への根接触はK5に含まれる。
その他の二点上界は、それ単独で全体2mとはしない。
R2/R3_SMALL_RADIUSの全体条件はL_SMALL_RADIUS、幾何の包絡とrankedの包絡は、それぞれ定義した費用判定L_GEOMETRY/L_RANKEDを別に残す。

INTERVAL_CONTACTはL_INTERVAL。A_E=m−lの等号の全体は、この原文の支持区間の剛性からも同じ条件に入る。
ONE_VACANCY_COMPLETEはS>2r、A_E=m−l−1全体を覆うので、VACANCY_CONTACT/ESCAPE/RELAY/FIRST_CONTACT_DEPTH/CYCLE_SCANの正の結論はその内側。均衡はK2。
DEFECT_EXITの穴とD区間数の条件はL_DEFECTに残す。

ORIGIN_WINDOWとMULTI_WINDOWは、最大費用点zを含むEEEへCη≤r+1で来る条件を持つ。
DEFICIT_WINDOWにα=A_E、δ=0を代入したものとなる。
L>lなら2l−r+1≥r+1、L=l>rでも2l−r≥r+2なので、いずれもL_DEFICITの費用窓に入る。均衡はK2。
OVERLAP_WINDOWは実際の禁止集合の重なりqを使うため、距離・費用の両方をL_OVERLAPへ独立に残す。
これらの到達条件を全E置換で保証されたものへ置き換えない。

REVERSE_CHAIN_CONTACTは二本ともC逆順というL_REVERSE。
REVERSE_LONG_TAIL_CONTACT/TWO_ROOT_REVERSE_CONTACT/SINGLETON_EQUALITY_REVERSE/MARGIN_EQUALITY_REVERSEはL_REVERSE_TAILへまとめる。
長鎖区間、根・末尾r+1点の順、短鎖とDの区間数の全前提を保つ。
短鎖位置の余裕μ≥1のとき、MARGIN_EQUALITY_REVERSE §3の等号配置はL−l+μ+2≥rを必要としない。この等号枝を費用窓の外へ落とさない。
μ=0の接する例へのTRANSLATION_BOUNDARY_CONTACTの帰着はK4にも入る。

PERIODIC_PはK8、PERIODIC_Y/PYはL_Y_PERIODIC。
ALIGNED_O3は位数三P又はK1/K2、PERIODIC_COREの不均衡追加はK4、均衡はK2。
NO_FIRST_ROTATION/REMAINING_SPLITは局所分類であり、適用先の周期Y又は同時根接触を別の全体定理として重ねて数えない。
ARBITRARY_R_OBSTRUCTION/E_ONLY_FAILURE/ROTATION_FIRST_FAILURE/TWO_ONE_ESCAPE/UNBALANCED_RADIUS_FAILUREは制限した方法の反例又は限界。そこから得た明示的な短い語の族は、対応する正の条件へ結ぶ。

## 6. 整理の正確な範囲

上記と条件登録により、固定361文書で明示された全DFAへの2m十分条件は、Ω外又は登録46判定式の和集合の内側として記録した。未分類文書は0。
新しい論理的帰結を無限にすべて生成したという意味ではない。各原文の補題の結合から新しい条件が得られれば、その証明と版を別に追加する。
補題の一般化・有限な成功標本・未検証のAI案を、暗黙に一般十分条件へ追加してはいない。
所在の漏れを検査する `check_registry.py` は、この数学的な含有の独立証明器ではない。
