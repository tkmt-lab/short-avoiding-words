# 部分定理の新しさと位置づけ

> 公開用証拠版（11月6日版を12月候補で改訂）。以下は2026-11-02〜05当時の数学的記録であり、当時の未完・候補・検査範囲を記す。原記録と編集後の対応は配布一式の SOURCE-EDITION.json に固定する。

2026-11-05 JST。入力 commit `cff34c24666f34c2458b8b33fb3afedece468e9b` の `inputs/frozen/next23/PARTIAL_THEOREM.md` を比較対象とした。

**任意サイズの構造部分族に対する条件付きの 2n−2 上界は、今回確認した既知の回避語上界から直接は得られない。ただし、限定した二文字・三点前像の枝の結果であり、一般予想も残余族も未解決である。**

この判定は文献上の位置づけの暫定評価である。同じ定理が既出である文献は今回の無料公開資料の調査では見つからなかったが、先取権の保証ではない。証明の再点検は担当していない。入力 README が記す check-11 の PASS は、文献上の新しさの証拠とは分けた。

## 1. 元の予想と現在の文献

**元の予想は、確認した2026年の総説でも未解決として扱われている。** 正確な原典は Andrzej Kisielewicz・Jakub Kowalski・Marek Szykuła の *Experiments with Synchronizing Automata*（CIAA 2016）、予想5である。入力 README の「Kari–Kisielewicz–Szykuła」は著者の取り違えであり、正しくは **Kisielewicz–Kowalski–Szykuła** である。[原典、§3・PDF p.9](https://arxiv.org/pdf/1607.04025v1)

原典の対象は **強連結かつ同期可能な完全DFA**。任意の状態 q に対して、q を全状態集合の像から外す長さ 2n−2 以下の語が存在するか、という主張である。リセット語長の Černý 予想とは異なる。原典 Table 2 の回避状態の予想の二文字全数確認は n=10 までであり、同表の別の行の n=12 と混同しない。

|資料・確認した版|確認箇所と本件への意味|
|---|---|
|Kisielewicz–Kowalski–Szykuła, 2016, *Experiments with Synchronizing Automata*。arXiv:1607.04025v1、2016-07-14|予想5と Table 2。問題設定の原典。[公開稿](https://arxiv.org/abs/1607.04025)|
|Szykuła, 2018, *Improving the upper bound on the length of the shortest reset words*。arXiv:1702.05455v5、2018-03-29、初稿2017|Lemma 2・4、Corollary 5。avoid-or-compress と一般の二次上界 (n−2)(n−1)+2。[公開稿](https://arxiv.org/pdf/1702.05455v5)|
|Berlinkov–Ferens–Szykuła, 2018/2021, *Complexity of Preimage Problems for Deterministic Finite Automata*／*Preimage problems for deterministic finite automata*。arXiv:1704.08233v4、2020-09-19|回避と補集合の前像拡張の対応、可避性判定と長さ制約付き判定の違い。JCSS版の Theorem 11–13。[公開稿](https://arxiv.org/pdf/1704.08233v4)、[MFCS 2018版](https://drops.dagstuhl.de/storage/00lipics/lipics-vol117-mfcs2018/LIPIcs.MFCS.2018.32/LIPIcs.MFCS.2018.32.pdf)|
|Ferens–Szykuła–Vorel, 2021, *Lower Bounds on Avoiding Thresholds*, MFCS 2021, Article 46|§1.2、§2、§5。線形下界の例、Eulerian 等の既知上界、改良された予想。[公開本文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol202-mfcs2021/LIPIcs.MFCS.2021.46/LIPIcs.MFCS.2021.46.pdf)|
|Volkov, 2022, *Synchronization of finite automata*, Russian Math. Surveys 77(5), 819–891|pp.862–863。回避語予想と二次上界を総説で照合。[無料本文の入口](https://www.mathnet.ru/eng/rm10005)|
|Zhu, 2024, *A Quadratic Upper Bound on the Reset Thresholds of Synchronizing Automata Containing a Transitive Permutation Group*|各文字の rank≥n−1 と、全状態上で推移的な置換群という前提を持つ、リセット語の結果。[公開本文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol323-fsttcs2024/LIPIcs.FSTTCS.2024.34/LIPIcs.FSTTCS.2024.34.pdf)|
|Volkov, 2025/2026, *List of Results on the Černý Conjecture and Reset Thresholds for Synchronizing Automata*。arXiv:2508.15655v4、2026-01-13|circular・one-cluster・Eulerian 等のクラスの区別を照合。リセット閾値の一覧である。[公開稿](https://arxiv.org/pdf/2508.15655v4)|
|Zhu, 2026, *The Černý Conjecture for One-Cluster Automata via Annular Spectral Descent*。arXiv:2607.19675v1、2026-07-22|one-cluster のリセット上界を主張する新しいプレプリント。定義と主張を照合し、証明の正しさ・査読状況は判定していない。[公開稿](https://arxiv.org/pdf/2607.19675v1)|
|Szykuła, 2026, *Synchronizing Automata: Open Problems*。arXiv:2608.24245v1、2026-08-25、AFL 2026|§2.2、印刷 p.35。回避閾値の予想を Conjecture 2 として掲載し、既知の一般上界は依然二次と説明。[公開稿](https://arxiv.org/pdf/2608.24245v1)|

2026年総説の Conjecture 2 は、文字どおりには強連結を省いた表記である。本件では2016年原典の強連結条件を維持する。一般の同期可能DFAには回避不能な吸収状態があり得るため、「全状態が可避」を条件なしに広げない。また、同総説の **Conjecture 5 は部分集合回避の別の予想**であり、2016年の Conjecture 5 と同一番号で引用しない。

2021年の既知の極端例 A_n は、一点を固定し残りを巡回する文字を持つという点で本件に近い。しかしもう一方の文字は rank n−1 で、特別な状態への前像は二点である。Theorem 4 の n≥7 の 2n−3 下界を、本件の rank n−2・三点前像の枝における鋭さの証拠には使えない。総説が述べる一般の n≥6 の下界と、この定理自身の範囲も区別する。

## 2. 今回の部分定理の正確な対象

対象は Q={*}⊔C、|C|=m、n=m+1 の二文字完全DFAで、b は * を固定し C を一巡、rank(a)=n−2、a⁻¹(*) は C 内の相異なる三点、かつ強連結・同期可能という枝に限られる。m≥4。rank n−2 の全ての文字配置を覆うものでも、任意のアルファベットを覆うものでもない。

入力 §2 の主張は、この枝で A∉R_new^(23) なら最短の * 回避長が 2m=2n−2 以下、という条件付き上界である。残余は、主周期側の点数 r、短い鎖長 l、追加周期上の点数 e がいずれも2以上の構造域 Ω のうち、

\[
R_{\rm new}^{(23)}=\{A\in\Omega:m\ge14,\ \bigwedge_{i=1}^{46}\neg\Pi_i(A),\
\neg J_E,\neg J_{\rm BAND},\neg J_V,\neg J_{\rm RELAY},\neg T_{22}\}.
\]

各条件は入力文書に記載された全前提を含む。46条件は重なり得る十分条件であり、46の互いに独立な一般定理とは数えない。旧 R_new^(21/22) から T_22 と m≤13 の範囲を取り除いた版である。**m≥14 は n≥15** に当たる。

有限部分について入力 §8 が報告しているのは、m=10–13 の U=Ω\(Π_1∪Π_2∪Π_3) における全数結果であり、一般の全DFAの全数ではない。本調査はその約15億写像の計算を実行・再現していない。入力 README の check-11 にある照合結果も文書上の情報として扱った。

なお、q∈C には、欠けた像の点 h∈H=Q\Qa を選び、hb^k=q となる 0≤k<m を取れば ab^k が回避語となる。長さは m=n−1 以下である。従って * の部分定理が成立する対象では、全状態について 2n−2 上界も成立する。これは対象枝の全体や R_new 内部まで解いたことにはならない。この短い帰結は文書の仮定からの紙上の推論である。

## 3. 既知の結果から直ちに従うか

**調べた定理の前提・結論を照合した範囲では、直ちには従わない。** 既存の一般補題を構造に合わせて鋭く使う余地までは否定できない。「既知の結果から絶対に導けない」という判定ではない。

|既知の道筋|本件での照合|判定|
|Szykuła 2018 の avoid-or-compress|Lemma 4 に S=Qa、A={*} を入れると、接頭文字 a を含めて (n−3)(n−1)+2=n²−4n+5 が得られる。n≥5 では 2n−2 より大きい|rank n−2 だけを代入した一般補題では線形目標に届かない|
|Eulerian DFA の一状態回避 n−1 上界|* の総入次数は a から3、b から1の計4、出次数は2。Eulerian ではない|直接適用できない|
|aperiodic／weakly acyclic 等の短い回避上界|b が長さ m≥4 の非自明な周期を持つ|その前提を満たさない|
|circular DFA、全状態上の推移的な置換群|b は * を固定し、a を含む語の rank は n−2 以下。置換語は b の冪しかなく、全状態の n-cycle は生じない|全状態上の circular／transitive の結果では閉じない|
|Zhu 2024 の推移的置換群を含むクラス|rank(a)=n−2 で各文字 rank≥n−1 を満たさず、置換群も * を固定する|二つの主要前提とも不一致。結論自体もリセット語の二次上界|
|one-cluster DFA、2026年の新しい主張を含む|b は二周期。a は e=0 なら一つの周期だが、e>0 では追加周期がある|枝全体は含まれない。e=0 にリセット上界が適用できても、そのまま 2n−2 の回避上界にはならない|
|completely reachable／1-contracting の方法|a を含む語の像は高々 n−2、含まない語は rank n。サイズ n−1 の像はない|その全到達性の前提を欠く|
|補集合の逆像・部分集合グラフの BFS|回避と前像拡張の対応、部分集合探索は既知。Preimage 論文の多項式可避性判定も、最短語を 2n−2 で保証するものではない|探索法自体を新手法としない。構造を使う費用評価・一般補題が新しさの候補|

Lemma 4 の代入では *∈Qa、|Qa|=n−2、* の可避性を使う。* は強連結・同期可能性から可避である。これは既知補題の適用範囲を確かめる紙上の式変形であり、新たな計算実験ではない。[2018稿、Lemma 4・Corollary 5](https://arxiv.org/pdf/1702.05455v5)

長さ制約付き回避の一般問題は、二文字・強連結・同期可能という条件の下でも NP 完全である。しかし、そこに本件の巡回文字・rank・三点前像の条件まで加えた困難性は、その定理からは分からない。本件を「NP困難な問題を解いた」とは書かない。[Preimage 現行稿、Theorem 13、PDF p.19](https://arxiv.org/pdf/1704.08233v4)

新しさの中心にできるのは、任意 m に対する O1/O2 の構造的閉鎖や、Ω 内の明確な幾何・費用条件から 2m 以下の回避語を作る補題である。既存条件の和集合を書き直しても新しい構造族の被覆は得られない。有限全数の成功も、無限族の証明とは別の補助的な裏づけとして提示するのが適切である。

## 4. 関連する研究分野と部分結果の範囲

この部分定理は、同期オートマトンの回避語と前像問題に関係する。

|研究分野|関連する研究と公開資料|
|同期オートマトンの回避語長|Marek Szykuła は原予想の共著者であり、2018年の上界と2026年の未解決問題総説の著者である。2021年の線形下界は Robert Ferens、Marek Szykuła、Vojtěch Vorel の共著である。[Szykuła の公式研究頁](https://sites.google.com/a/cs.uni.wroc.pl/msz/)|
|回避閾値の下界|2021年の下界論文の共著者 Vojtěch Vorel は University of Hradec Králové の職員一覧に掲載されている。[学科の職員一覧](https://www.uhk.cz/en/faculty-of-informatics-and-management/about-faculty/departments-and-units/department-of-informatics-and-quantitative-methods/staff)|
|変換半群・周期構造・リセット閾値|Mikhail V. Volkov の2022年総説と2025/2026年のクラス別一覧、Yinfeng Zhu の2024年の推移的群の結果と2026年の one-cluster 稿は、比較対象の周期構造を扱う。|

O1/O2 の一般補題と、残る周期構造に対する十分条件は、構造に応じて線形費用の回避語を得る範囲を示す。46条件の詳細、有限確認、依存表は、それぞれ十分条件の前提、検算した範囲、利用した補題を記録する。

ここで扱うのは、限定された二文字オートマトンのクラスにおける短い回避語である。

残余を開いた問いとして示す形も数学的に自然である。ただし問いは、

\[
\text{Does every }A\in R_{\rm new}^{(23)}\text{ satisfy }\mathcal C_A(*)\le2n-2?
\]

とする。**R_new が空かどうかとは分ける。** R_new は現在の十分条件から漏れた族であり、非空でも全てが予想を満たす可能性がある。残余が一つの論理式にまとまっていても、一つのオートマトンや一つの局所配置だけが残る意味ではない。「予想の最後の一例」「反例の候補が確定した」とは表現しない。この残余はここで用いた手法に由来する未解決域であり、先行著者が同じ族を開いた問題として定式化したとは主張しない。

## 5. 先行研究との関係

本稿は、Kisielewicz・Kowalski・Szykuła が2016年に提起した、強連結な同期可能オートマトンの各状態を長さ 2n−2 以下の語で回避できるかという予想について、限定された二文字オートマトンの族を調べる。一方の文字が一状態を固定して残りを巡回し、他方が階数 n−2 と三点の前像を持つ場合に、周期と鎖の構造から短い回避語を構成し、明示した残余族を除く範囲で予想の上界を得る。残余族に同じ上界が成立するかは開いた問いとして残す。問題を明確にした Kisielewicz・Kowalski・Szykuła、一般の回避語上界の比較基準を与えた Szykuła、線形下界と近い周期構造の例を与えた Ferens・Szykuła・Vorel の先行研究に感謝する。

この文献調査では主定理が依存する証明を再点検していない。残余族の条件は §2 にある。謝意は各著者の公刊された貢献に対するものである。

## 6. 調査と確認の境界

無料の公開一次資料を Web 検索と arXiv・出版社・著者の公開頁で調べ、本文の前提と該当定理を照合した。2016年原典、2018年回避語補題、2021年下界／前像論文、2022年総説、2024年の近接クラス、2025–2026年の一覧とプレプリント、2026年総説を含む。arXiv の版と更新日は概要頁で確認した。期間全体の全論文を網羅したという意味ではない。

研究側は入力 commit に固定した `PARTIAL_THEOREM.md` と README だけを読み、研究コード・探索器・試行データを読んでいない。新しい科学計算・標本確認・全数計算はゼロ。原典照合と前節の短い紙上の帰結はこの単独担当が行い、別 agent による独立レビューは行っていない。check-11 の内容は README の記載を確認した範囲であり、その報告本体の再監査ではない。

取得 URL・時刻・SHA256・サイズは [downloads.json](downloads.json)、入力固定は inputs.json (historical source inputs.json, not bundled)、確認内容は CHECKS.md (historical source CHECKS.md, not bundled) に記録した。無料の原資料はローカルの `cache/` に保存し、著作物の再配布を避けて Git 対象から除外した。

## 取れなかった無料の資料

結論に必要な上表の本文は全て取得できた。Volkov 2022 の PDF は最初 HTTP 503 だったが、同じ無料の出版社経路からの再取得で解消した。

2021年 *Lower Bounds on Avoiding Thresholds* の arXiv 版を探す過程で、誤った推測ID `2108.03961` が別分野の論文だと判明したため除外した。今回この論文の正しい arXiv ID は確定しておらず、MFCS の無料公式本文を根拠とした。誤取得の記録は downloads.json に除外理由つきで残した。未公開稿・有料限定資料・未索引の結果までは確認できていない。
