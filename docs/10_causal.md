# 第10回　因果推論入門：RCTと観察研究

**12/15（火）Ⅲ講 13:00〜14:40・B402教室**

> 「効いた」のか、「もともとそういう人が選んだ」だけなのか

---


<!-- LINKS:START -->
!!! info "今日のリンク"
    - [📊 スライドを開く](slides/10.html)
    - [📓 Colabノートを開く（10_causal.ipynb）](https://colab.research.google.com/github/aonoa68/toukei-2/blob/main/colab/10_causal.ipynb)
    - [📝 課題を提出する（Moodle・第10回）](https://moodle.hokusei.ac.jp/mod/assign/view.php?id=990645)
    - 課題の本文は**このページの末尾**にあります
    - [🤖 NotebookLMで復習する](https://notebook.google.com/notebook/e27a15ca-8b60-4d41-aab6-acf1daad2327)（この回の内容をAIに質問できます。7分50秒の解説動画もあります）
<!-- LINKS:END -->

!!! tip "考え方をガイドで確かめる"
    この回の考え方は、統計の考え方ガイドの[「相関と因果」](https://aonoa68.github.io/teaching/guide/correlation/)でも解説しています。霊長類のデータを動かしながら確かめられます。

## この回のゴール

- 因果が **反事実**（同じ人の「した世界 vs しない世界」）の比較であることを理解する
- **交絡** が観察データで見せかけの効果を作ることを見抜く
- **RCT（ランダム化比較試験）** がなぜ因果を示せるか＝ランダム化が処置を交絡から **独立** にするから、を説明できる
- 観察研究の限界（交絡・標本抽出の偏り）を理解する
- **発展**：平均因果効果 $E[Y(1)]-E[Y(0)]$ を定義し、ランダム化がそれを $E[Y\mid T=1]-E[Y\mid T=0]$ と一致させることを、自分で導ける

到達目標との対応：**G3（因果推論の基礎を理解し、観察データからの安易な因果主張を見抜ける）** の出発点。

---

## 前回の答案から

!!! note "この節は、授業で話すことと**同じもの**です"
    12月15日の授業の冒頭では、**このページのこの節を画面に出して、そのまま読みます。**
    口だけで足す情報はありません。板書もしません。

    つまり、**この節を読んだ人は、授業に出た人とまったく同じものを受け取っています。**
    出られなかった回も、ここで追いつけます。

    第10回以降も同じで、**前の回の講評は毎回ここ**（次の回のページの「前回の答案から」）に載せます。
    「授業で言ったきり、どこにも残っていない話」は作りません。

第9回（効果量とp値批判）の記述（パートB・60点）は、**17名**が提出した。**採点は12月14日に終わっている。**
**17名中10名が満点**、平均 56.1点。

!!! success "この回の核心を、そのまま言い当てた一文があった"
    > 「**p値は『差の重要さ』ではなく『標本の大きさ』を表している**」

    この一文が、第9回で持ち帰ってほしかったことのすべてである。

    多くの答案が、役割分担を正しく書けていた。

    | | 標本サイズ n との関係 | 何を表すか |
    |---|---|---|
    | **p値** | n を大きくすれば、どんな小さな差でも有意になる | 「この差が偶然で出る確率」であって、差の大きさではない |
    | **効果量 d** | 計算式に n が入らない | ばらつきを単位にした**差の大きさそのもの** |

    とくに良かったのは、この書き方である。

    > 「効果量dは**変わらないまま**、p値だけが小さくなる」

    片方が動き、もう片方が動かない。**その対比**が書けている人は、仕組みを掴んでいる。
    ノートで各群100人と各群10万人を見比べたとき、**dの値がほとんど動かなかったこと**を確かめてほしい。

!!! warning "もう一方の誤解のほうが危ない ―― 非有意は「差がない」ではない"
    B2では「有意だが重要でない」側を選ぶ人が多かったが、
    **「重要そうだが（標本が小さく）有意と言えない」**側を選んだ答案もあった。
    実はこちらのほうが危ない誤解である。

    - 友人6人で試した勉強法で平均点が大きく上がったのに、有意にならなかった
    - → 「効果がない」のではなく、**人数が少なくて見つけられなかった**（**検出力**の不足）

    さらに一歩進んだ指摘もあった。

    > 「少人数では、**効果量の推定値も不安定**になる」

    そのとおりである。小標本では、d そのものが当てにならない。
    「d が大きいから効果がある」とも言い切れない、ということまで含めて読む必要がある。

!!! info "引用について ―― 5名から観点③（根拠・6点）を引いた"
    この回のB1は「**Colabが出した数値を1つ以上引用すること**」が条件だった。**5名が引用なしだった。**

    惜しかったのは2つ。

    1. **課題文に書いてある「0.5ポイント」を引いた人。**
       それは問題文に印刷してある値であって、**ノートの出力ではない。**
       自分の画面に出た d や p値、検出力、必要人数のどれかを引くこと。
    2. 🔴 **「効果量 d＝、p値＝と算出された」と、値が空欄のまま出した人。**
       引用するつもりで書き始めて、数字を入れ忘れている。
       **提出する前に、穴が埋まっているかを一度だけ見返すこと。**

!!! info "B2は「設問の形」に合わせる"
    B2は「**あなたの身近な例を1つ考え**、①p値だけを見るとどんな間違った判断をしてしまうか、
    ②効果量も見ると判断はどう変わるか」の2点を書く問題だった。

    **効果量の説明だけで終わっていた答案**が1つあった。内容は正確だったが、
    聞かれているのは**具体的な場面に即して、判断がどう変わるか**である。
    一般論で終わらず、**自分が挙げた例に戻って**書くこと。

!!! danger "こちらの不備を1つ ―― 課題文に値を書いてしまっていた"
    「引用には**自分の画面に出た値**を使うこと。ここには値を書かない」と言っておきながら、
    **こちらが課題文に具体的な値を書いていた箇所**があった。

    - **第9回**：引ける量の例として、**検出力の具体的な値**を書いていた
    - **第10回**：「RCTで得られた差」のあとに、**答えにあたる値**を書いていた

    どちらも **2026年12月13日に削除した。**
    **すでにその値を引用して提出した人を、減点することはない。**
    直したあとの課題文は、このページと第9回のページで確認できる。

!!! note "出し直しについて"
    出し直しの締切は **2027年1月26日(火) 23:59**（第1回から第14回まで共通）。

    - いまの点は残る。**直して点が下がることは絶対にない。**
    - 期限内に出したものを直した場合は、**増えたぶんの半分**が乗る。

    **B2が白紙のまま提出された答案が1件あった。**講評欄にも書いたので、出し直してほしい。
    くわしくは[ホーム](index.md)を見ること。

---

## 1. 直感クイズ ―― サプリは効いたのか？

!!! info "先に定義 ―― 処置・観察研究・RCT"
    今日は「**効いたのか**」を確かめる話である。使う言葉を先に決めておく。

    | 言葉 | 意味 | 今日の例 |
    |---|---|---|
    | **処置**（treatment） | 効果を知りたい**働きかけ**。受けた／受けなかったで分ける | サプリを飲む／飲まない |
    | **観察研究** | 処置を受けるかどうかを**本人が決めた**データを、あとから眺める研究 | 飲んでいる人を調べる |
    | **RCT（ランダム化比較試験）** | 処置を受けるかどうかを**くじ引きで決める**研究 | くじで飲む人を決める |

    🔴 **この2つの違いが、今日のすべてである。**
    誰が処置を受けるかを、**本人が決めたか、くじが決めたか。**違うのはそこだけ。
    なぜその一点が決定的なのかを、§1から§4で順に見ていく。

!!! tip "今日、あなたも知らないうちにRCTに参加しているかもしれない"
    検索エンジンやSNS、通販サイトは、新しい画面や機能を入れるとき、
    **利用者をくじで2つに分けて、古い画面と新しい画面を見せ比べている。**
    これを **A/Bテスト** と呼ぶ。名前は違うが、**やっていることはRCTそのもの**である。
    情報科学では「RCT」より「A/Bテスト」という呼び方で出会うことが多い。

    | 分野 | 知りたい因果 | くじで割り当てるもの |
    |---|---|---|
    | 医学 | 薬は病気を防ぐか | 薬／プラセボ（偽薬） |
    | 教育 | その教え方で学力は上がるか | 教え方A／教え方B |
    | 情報科学 | 画面を変えると使われるか | 旧UI／新UI |
    | 経済学 | 報酬があると行動が変わるか | 報酬あり／なし |

    どれも**割り当てをくじが決めている**という一点だけが共通で、それが効く理由は§4で見る。


あるサプリの利用者を調べたら、**飲んでいる人のほうが健康だった**。これは「サプリが健康にする」という因果の証拠か？

なりそうに見える。だが ―― サプリを自分から飲む人は、そもそも **健康志向が高い**（運動する・食事に気をつける）人が多いのでは？ だとすれば、健康なのはサプリのおかげではなく、**もともとそういう人が飲んでいるだけ** かもしれない。

この「健康志向」のように、**原因の候補と結果の両方に影響する隠れた要因**を **交絡（confounder）** と呼ぶ。

---

## 2. 因果とは「反事実」の比較

「サプリが効いた」とは本当はこういう意味だ：

> 同じ人が、サプリを飲んだ世界と、飲まなかった世界を比べて、健康に差がある。

まず、架空の2人で考えてみる（**数値は説明のための作り話**である）。

| | サプリを飲んだ場合 | 飲まなかった場合 | その人の因果効果 |
|---|---:|---:|---:|
| Aさん | 健康度 80 | 健康度 70 | **+10** |
| Bさん | 健康度 65 | 健康度 65 | **0** |

Aさんにはサプリが効き、Bさんには効いていない。これが「効いた／効かない」の本当の意味である。

**だが、この表は現実には絶対に埋まらない。**Aさんが実際にサプリを飲んだなら、
観測できるのは 80 のほうだけで、「飲まなかった場合の 70」は**永久に分からない**。

このように、1人について「飲んだ場合」と「飲まなかった場合」の両方は観測できない（**反事実**）。だから「飲んだ人の集団」と「飲まなかった人の集団」を比べる。このとき2つの集団が **健康志向などでそろっていない** と、比較は因果ではなく交絡を映す。

???+ note "【発展】導出①：因果効果を式で書く ―― 観測できない量を定義する"

    1人の個体 $i$ について、2つの世界を考える。

    - $Y_i(1)$：処置を受けた世界（サプリを飲んだ）での結果
    - $Y_i(0)$：受けなかった世界での結果

    個体 $i$ の因果効果は、この2つの差である。

    $$\tau_i = Y_i(1) - Y_i(0)$$

    集団全体で平均したものを**平均因果効果**という。

    $$\tau = E[Y(1) - Y(0)] = E[Y(1)] - E[Y(0)]$$

    ところが、実際に観測できるのは片方だけだ。処置の有無を $T_i$（飲んだら 1、飲まなければ 0）と書くと、観測される結果は

    $$Y_i = T_i \, Y_i(1) + (1 - T_i) \, Y_i(0)$$

    $T_i=1$ の人からは $Y_i(1)$ しか見えず、$Y_i(0)$ は永久に分からない。$T_i=0$ ならその逆。つまり **$\tau_i$ は、どの個体についても計算できない**。これを因果推論の根本問題という。

    上の「同じ人の、した世界と、しない世界を比べる」という言葉が、そのまま $Y_i(1) - Y_i(0)$ という式になっている。そして式に書いた瞬間に、それが観測できないことも見えてしまう。だから因果推論は、**観測できない量を、観測できる量からどう言い当てるか**という問題になる。

    **使った数学**：記号の定義と場合分けのみ。確率も微分も使っていない。

---

## 3. シミュレーション：交絡が「効果」を捏造する

架空の世界を1つ作って、何が起きるか見る。設定はこうである。

- **健康志向**を数値で表す（平均0、高いほど健康に気をつかう人）
- **健康状態**は「健康度」という架空の点数で表し、**健康志向が高いほど高くなる**ように決める
- 🔴 **サプリには、健康度を上げる効果をまったく持たせない（本当の効果はゼロ）**
- ただし、**健康志向が高い人ほど、自分からサプリを飲む**ようにする

この世界で「飲んだ人 vs 飲まない人」を比べると：

| | 値 |
|---|---|
| サプリの本当の効果 | 0 |
| 観察データの「飲んだ人 − 飲まない人」の健康差 | **+9.4** |

**効果ゼロのはずなのに、飲んだ人のほうがずっと健康に見える。** 差の正体は、飲む人と飲まない人で **健康志向が偏っている**こと（飲んだ群 +0.58 / 飲まない群 −0.61）。

観察研究では「飲むかどうか」を本人が決めるので、**処置（飲む）と交絡（健康志向）が独立でない**。第6回からの言葉そのものだ。

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 392" role="img" aria-labelledby="cft cfd" style="width:100%;height:auto;max-width:720px;display:block;margin:0.8em auto" font-family="system-ui,-apple-system,'Hiragino Sans','Yu Gothic',Meiryo,sans-serif" font-size="13"><title id="cft">サプリの効果はゼロなのに、飲んだ人のほうが健康に見える</title><desc id="cfd">横軸は健康志向、縦軸は健康。サプリの効果はゼロに設定してある。それでも飲んだ人（青）は健康志向が高いほうに偏っているので（平均+0.58 対 -0.60）、単純に平均を比べると+9.4の差が出る。同じ健康志向の帯の中だけで比べれば差は+0.6しかない。見えていた差は、健康志向の差がそのまま映ったものである。</desc><text x="0.0" y="30.0" font-size="13.5" text-anchor="start" font-weight="bold" fill="currentColor" fill-opacity="1.0">効果ゼロの世界で、差が +9 も出てしまう</text><rect x="262.7" y="72.0" width="57.3" height="190.0" rx="3" ry="3" fill="#ef6c00" fill-opacity="0.12" stroke="#ef6c00" stroke-width="1" stroke-opacity="0.5"/><text x="291.3" y="62.0" font-size="11" text-anchor="middle" font-weight="bold" fill="#ef6c00" fill-opacity="1.0">同じ健康志向の帯</text><circle cx="240.5" cy="198.7" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="363.2" cy="122.3" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="263.3" cy="196.3" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="137.0" cy="232.3" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="317.1" cy="167.5" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="287.5" cy="175.9" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="375.7" cy="169.5" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="198.4" cy="199.9" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="353.0" cy="140.7" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="209.9" cy="218.3" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="461.9" cy="136.2" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="230.9" cy="206.8" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="287.2" cy="163.7" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="368.1" cy="164.8" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="299.2" cy="177.6" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="274.0" cy="181.1" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="369.7" cy="163.0" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="246.5" cy="191.6" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="197.2" cy="200.5" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="302.4" cy="194.2" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="203.5" cy="211.0" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="388.5" cy="137.4" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="272.0" cy="194.3" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="140.1" cy="248.1" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="241.1" cy="189.1" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="232.5" cy="207.4" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="278.8" cy="195.4" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="376.2" cy="166.2" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="354.9" cy="151.1" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="346.7" cy="160.3" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="247.7" cy="197.1" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="304.9" cy="146.6" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="158.7" cy="227.2" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="369.1" cy="156.6" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="401.9" cy="130.5" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="238.5" cy="196.6" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="196.0" cy="196.6" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="131.8" cy="233.6" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="228.1" cy="208.4" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="336.6" cy="161.8" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="215.5" cy="206.2" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="302.7" cy="181.3" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="349.7" cy="178.0" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="294.6" cy="184.9" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="287.6" cy="181.0" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="241.5" cy="195.3" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="280.5" cy="181.2" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="203.3" cy="202.9" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="417.9" cy="134.3" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="222.6" cy="183.7" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="332.2" cy="165.1" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="337.6" cy="159.2" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="244.3" cy="220.3" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="423.8" cy="136.1" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="406.6" cy="132.5" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="243.6" cy="188.2" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="221.2" cy="185.4" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="349.4" cy="157.8" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="318.7" cy="172.3" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="346.8" cy="152.1" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="321.3" cy="170.5" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="129.1" cy="227.5" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="396.3" cy="148.5" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="397.8" cy="139.1" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="328.0" cy="152.8" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="346.5" cy="135.7" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="231.0" cy="203.9" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="369.8" cy="145.8" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="244.1" cy="180.4" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="287.5" cy="183.7" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="369.6" cy="163.2" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="134.2" cy="212.0" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="307.3" cy="164.4" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="249.0" cy="196.0" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="299.6" cy="175.7" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="232.7" cy="205.3" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="327.8" cy="160.9" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="387.4" cy="149.2" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="362.8" cy="166.6" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="385.2" cy="157.7" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="423.2" cy="129.6" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="338.5" cy="163.5" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="377.8" cy="139.3" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="250.9" cy="193.2" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="347.5" cy="152.2" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="264.9" cy="197.0" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="198.2" cy="170.7" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="392.5" cy="154.0" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="253.7" cy="203.8" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="281.2" cy="201.4" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="381.2" cy="148.3" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="374.7" cy="149.1" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="303.2" cy="177.0" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="342.9" cy="178.5" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="232.4" cy="208.8" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="323.2" cy="160.5" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="370.2" cy="162.6" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="313.5" cy="163.3" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="260.4" cy="187.2" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="272.1" cy="173.3" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="252.8" cy="169.2" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="391.8" cy="137.9" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="396.9" cy="127.3" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="336.3" cy="157.7" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="252.6" cy="182.5" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="366.1" cy="154.8" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="348.9" cy="160.0" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="350.1" cy="142.5" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="195.7" cy="243.4" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="190.8" cy="226.7" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="281.0" cy="182.7" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="349.9" cy="152.6" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="263.0" cy="197.7" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="353.3" cy="142.1" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="115.7" cy="237.6" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="448.5" cy="106.7" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="316.0" cy="172.4" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="229.7" cy="192.0" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="290.1" cy="181.2" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="149.3" cy="236.0" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="310.6" cy="169.5" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="412.4" cy="133.9" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="104.4" cy="245.6" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="324.7" cy="163.5" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="299.9" cy="163.5" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="456.9" cy="106.0" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="324.5" cy="170.1" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="284.9" cy="167.7" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="235.7" cy="203.5" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="246.5" cy="175.8" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="271.4" cy="154.3" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="173.6" cy="219.7" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="309.5" cy="167.0" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="251.3" cy="184.3" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="299.7" cy="170.5" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="381.7" cy="175.6" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="135.7" cy="211.5" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="296.7" cy="173.0" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="271.8" cy="198.6" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="307.3" cy="179.7" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="285.5" cy="171.9" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="298.4" cy="156.0" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="344.8" cy="187.6" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="289.5" cy="200.5" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="194.8" cy="222.8" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="346.2" cy="169.7" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="306.3" cy="177.6" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="226.1" cy="211.1" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="81.1" cy="240.6" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="336.1" cy="191.4" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="338.2" cy="153.9" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="376.6" cy="139.7" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="278.4" cy="181.1" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="289.2" cy="182.3" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="228.1" cy="194.7" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="236.0" cy="198.1" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="405.1" cy="137.5" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="381.4" cy="123.9" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="227.0" cy="191.2" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="221.4" cy="208.1" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="416.7" cy="126.8" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="367.5" cy="151.1" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="230.2" cy="188.0" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="379.2" cy="140.2" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="382.9" cy="150.3" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="228.9" cy="211.5" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="418.7" cy="140.4" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="202.1" cy="217.9" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="122.8" cy="235.5" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="408.9" cy="133.5" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="121.7" cy="243.6" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="245.2" cy="201.4" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="277.8" cy="168.7" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="269.6" cy="182.0" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="184.0" cy="208.7" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="278.9" cy="191.1" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="246.0" cy="182.1" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="187.6" cy="218.1" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="410.0" cy="120.5" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="375.3" cy="134.3" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="343.9" cy="155.1" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="293.8" cy="179.5" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="456.8" cy="126.1" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="308.9" cy="167.8" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="290.0" cy="176.0" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="383.2" cy="154.4" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="271.8" cy="175.1" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="219.4" cy="208.0" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="217.0" cy="201.3" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="440.4" cy="142.3" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="235.2" cy="202.4" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="322.8" cy="170.0" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="284.4" cy="182.4" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="218.8" cy="212.5" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="317.5" cy="183.8" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="250.9" cy="182.1" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="199.7" cy="231.2" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="168.0" cy="206.6" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="346.3" cy="159.2" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="315.0" cy="161.8" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="342.7" cy="155.7" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="351.9" cy="151.4" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="281.4" cy="166.8" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="274.3" cy="195.5" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="257.1" cy="206.3" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="372.1" cy="144.3" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="245.1" cy="170.0" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="209.4" cy="191.6" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="275.6" cy="201.0" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="206.4" cy="202.2" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="387.8" cy="150.4" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="443.7" cy="118.4" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="330.2" cy="162.9" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="425.4" cy="127.0" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="169.0" cy="210.4" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="202.0" cy="177.2" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="277.1" cy="188.5" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="308.5" cy="186.9" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="261.8" cy="199.3" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="395.9" cy="147.7" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="259.2" cy="181.3" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="360.9" cy="169.5" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="228.6" cy="203.4" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="251.9" cy="204.7" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="319.8" cy="149.3" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="187.2" cy="234.0" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="170.1" cy="188.3" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="343.5" cy="163.6" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="225.5" cy="189.8" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="203.0" cy="217.9" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="376.2" cy="120.9" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="255.2" cy="188.7" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="322.4" cy="155.7" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="493.8" cy="115.3" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="216.0" cy="177.8" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="259.1" cy="180.9" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="346.8" cy="164.3" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="290.4" cy="175.2" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="249.8" cy="192.9" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="378.1" cy="146.7" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="306.6" cy="174.6" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="243.2" cy="192.5" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="301.2" cy="183.3" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="341.9" cy="164.7" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="282.3" cy="171.7" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="249.3" cy="188.9" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="228.0" cy="183.1" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="404.2" cy="141.2" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="98.9" cy="237.2" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="413.0" cy="145.3" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="212.7" cy="209.3" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="101.3" cy="244.5" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="280.3" cy="163.2" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="304.6" cy="162.4" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="303.3" cy="161.0" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="499.4" cy="80.0" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="342.8" cy="172.6" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="363.9" cy="130.7" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="429.6" cy="126.6" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="242.6" cy="184.1" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="428.2" cy="141.3" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="264.2" cy="179.8" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="199.7" cy="232.2" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="128.8" cy="244.9" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="251.1" cy="193.8" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="256.2" cy="198.6" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="303.5" cy="184.5" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="421.2" cy="135.5" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="390.9" cy="137.2" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="149.9" cy="220.7" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="335.3" cy="169.0" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="388.2" cy="142.3" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="540.9" cy="95.7" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="382.8" cy="139.1" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="191.7" cy="213.1" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="219.7" cy="195.7" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="159.9" cy="225.7" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="147.1" cy="232.7" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="329.2" cy="170.7" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="112.6" cy="238.6" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="318.4" cy="161.4" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="333.1" cy="168.5" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="260.3" cy="182.3" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="229.5" cy="211.9" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="365.5" cy="149.8" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="437.0" cy="124.7" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="488.0" cy="123.2" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="284.8" cy="167.9" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="84.2" cy="227.8" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="294.6" cy="166.5" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="256.0" cy="196.6" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="226.2" cy="214.7" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="473.4" cy="112.3" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="163.2" cy="233.0" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="280.3" cy="164.3" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="371.3" cy="128.3" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="396.0" cy="143.1" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="292.9" cy="174.8" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="290.4" cy="163.1" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="108.7" cy="241.4" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="395.2" cy="145.9" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="316.7" cy="168.1" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="225.9" cy="209.0" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="288.6" cy="190.6" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="235.0" cy="220.9" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="361.8" cy="163.2" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="341.0" cy="145.0" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="218.9" cy="197.2" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="235.5" cy="171.6" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="364.4" cy="160.9" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="441.4" cy="128.4" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="354.4" cy="145.1" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="124.4" cy="238.4" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="203.8" cy="224.9" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="192.7" cy="207.2" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="326.6" cy="168.3" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="309.8" cy="176.4" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="213.7" cy="199.2" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="380.9" cy="157.3" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="284.8" cy="188.6" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="294.9" cy="179.1" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="203.7" cy="200.0" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="263.9" cy="183.9" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="287.9" cy="175.2" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="203.7" cy="211.6" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="226.4" cy="197.5" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="258.7" cy="202.9" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="291.5" cy="204.4" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="276.6" cy="187.2" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="359.6" cy="163.3" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="198.4" cy="234.9" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="139.5" cy="238.7" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="317.7" cy="158.9" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="311.2" cy="167.0" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="195.4" cy="229.8" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="150.4" cy="244.5" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="209.9" cy="195.0" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="194.5" cy="214.5" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="303.2" cy="179.7" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="264.3" cy="211.0" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="292.0" cy="181.0" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="270.0" cy="188.2" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="181.9" cy="205.6" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="293.9" cy="181.7" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="253.8" cy="176.7" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="230.1" cy="200.5" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="322.4" cy="152.5" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="357.7" cy="165.4" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="205.0" cy="215.4" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="227.7" cy="219.7" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="328.4" cy="170.5" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="251.1" cy="192.5" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="324.7" cy="158.3" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="357.1" cy="152.1" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="338.7" cy="178.7" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="252.2" cy="215.2" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="388.1" cy="144.9" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="481.3" cy="118.3" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="248.6" cy="184.9" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="259.9" cy="184.2" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="502.9" cy="105.5" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="239.7" cy="218.0" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="360.8" cy="146.9" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="345.2" cy="150.6" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="315.0" cy="178.7" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="120.5" cy="229.5" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="396.9" cy="159.9" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="276.5" cy="197.7" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="274.2" cy="190.0" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="376.7" cy="155.6" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="270.2" cy="195.0" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="339.5" cy="161.2" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="273.4" cy="182.7" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="406.0" cy="137.4" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="264.5" cy="180.1" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="269.5" cy="184.5" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="379.4" cy="160.5" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="273.6" cy="182.7" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="126.3" cy="254.0" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="219.6" cy="175.6" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="242.4" cy="211.5" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="323.9" cy="145.8" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="126.9" cy="245.6" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="268.6" cy="184.9" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="299.7" cy="176.6" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="226.6" cy="231.1" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="489.1" cy="133.1" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="234.3" cy="195.4" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="330.2" cy="149.5" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="288.0" cy="179.4" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="406.8" cy="155.0" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="194.1" cy="236.2" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="339.7" cy="125.4" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="377.2" cy="150.6" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="325.7" cy="171.9" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="159.8" cy="218.6" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="261.3" cy="209.5" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="323.5" cy="155.8" r="2.6" fill="#00897b" fill-opacity="0.5"/><circle cx="309.4" cy="173.1" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><circle cx="262.4" cy="180.5" r="2.6" fill="#5c6bc0" fill-opacity="0.5"/><line x1="346.4" y1="149.9" x2="346.4" y2="169.9" stroke="#5c6bc0" stroke-width="2.6" stroke-opacity="1.0"/><line x1="336.4" y1="159.9" x2="356.4" y2="159.9" stroke="#5c6bc0" stroke-width="2.6" stroke-opacity="1.0"/><line x1="234.0" y1="187.2" x2="234.0" y2="207.2" stroke="#00897b" stroke-width="2.6" stroke-opacity="1.0"/><line x1="224.0" y1="197.2" x2="244.0" y2="197.2" stroke="#00897b" stroke-width="2.6" stroke-opacity="1.0"/><line x1="62.0" y1="262.0" x2="560.0" y2="262.0" stroke="currentColor" stroke-width="1" stroke-opacity="0.4"/><line x1="62.0" y1="72.0" x2="62.0" y2="262.0" stroke="currentColor" stroke-width="1" stroke-opacity="0.4"/><text x="100.2" y="281.0" font-size="11" text-anchor="middle" fill="currentColor" fill-opacity="0.7">−2</text><text x="195.8" y="281.0" font-size="11" text-anchor="middle" fill="currentColor" fill-opacity="0.7">−1</text><text x="291.3" y="281.0" font-size="11" text-anchor="middle" fill="currentColor" fill-opacity="0.7">0</text><text x="386.9" y="281.0" font-size="11" text-anchor="middle" fill="currentColor" fill-opacity="0.7">1</text><text x="482.4" y="281.0" font-size="11" text-anchor="middle" fill="currentColor" fill-opacity="0.7">2</text><text x="311.0" y="302.0" font-size="11.5" text-anchor="middle" fill="currentColor" fill-opacity="0.8">健康志向</text><text x="54.0" y="60.0" font-size="11.5" text-anchor="start" fill="currentColor" fill-opacity="0.8">健康</text><circle cx="578.0" cy="104.0" r="5" fill="#5c6bc0" fill-opacity="0.6"/><text x="592.0" y="108.0" font-size="11.5" text-anchor="start" fill="currentColor" fill-opacity="1.0">飲んだ人</text><text x="592.0" y="124.0" font-size="11" text-anchor="start" fill="currentColor" fill-opacity="0.8">健康志向 平均 ＋0.58</text><circle cx="578.0" cy="152.0" r="5" fill="#00897b" fill-opacity="0.6"/><text x="592.0" y="156.0" font-size="11.5" text-anchor="start" fill="currentColor" fill-opacity="1.0">飲まない人</text><text x="592.0" y="172.0" font-size="11" text-anchor="start" fill="currentColor" fill-opacity="0.8">健康志向 平均 −0.60</text><text x="578.0" y="206.0" font-size="11.5" text-anchor="start" fill="currentColor" fill-opacity="1.0">単純に比べると</text><text x="578.0" y="226.0" font-size="15" text-anchor="start" font-weight="bold" fill="#c62828" fill-opacity="1.0">＋9.4</text><text x="578.0" y="248.0" font-size="11.5" text-anchor="start" fill="currentColor" fill-opacity="1.0">帯の中だけなら</text><text x="578.0" y="268.0" font-size="15" text-anchor="start" font-weight="bold" fill="#ef6c00" fill-opacity="1.0">＋0.6</text><text x="0.0" y="320.0" font-size="11.5" text-anchor="start" fill="currentColor" fill-opacity="0.95">差の正体は、飲む人と飲まない人で健康志向が偏っていること。本人が飲むかどうかを決めるかぎり、この偏りは消えない。</text><text x="0.0" y="344.0" font-size="11.5" text-anchor="start" fill="currentColor" fill-opacity="0.95">くじ引きで決めれば、2つの群の健康志向はそろう。だから2群の差から効果を偏りなく推定できる。ただし偶然のぶんのずれは残る。</text><text x="0.0" y="378.0" font-size="11" text-anchor="start" fill="currentColor" fill-opacity="0.7">（本文と同じ仕組みで作り直した模式図・n=400。乱数が違うので、本文の数値とわずかにずれる。）</text></svg>

---

## 4. RCT ―― ランダム化が交絡を断ち切る

本当の効果を知るには、**くじ引きで誰がサプリを飲むかを決める**。これが **RCT**。
本人の健康志向を見ずに割り当てるので、2群の健康志向は**ランダム化を繰り返したときに平均的にそろう**。
🔴 **実際の1回の実験では、偶然の差が残る。**

| | 飲んだ群の健康志向 | 飲まない群 | 推定された効果 |
|---|---|---|---|
| 観察研究（本人が選ぶ） | +0.58 | −0.61 | +9.4（捏造） |
| RCT（くじで割当） | ≈0.00 | ≈−0.06 | **+0.5（≈真の効果0）** |

ランダム化の威力は **「処置」を「交絡」から独立にする**こと。くじ引きは健康志向を見ないので、
**2群の差から、サプリの因果効果を「偏りなく」推定できる。**これがRCTが「因果推論の金字塔」と呼ばれる理由だ。

!!! question "🔴 確認 ―― 本当の効果は0なのに、RCTは +0.5 と出た。なぜか"
    「偏りなく推定できる」は、**毎回ぴったり当たる**という意味ではない。

    くじで分けても、2つの群が**完全に同じ**になるわけではない。
    たまたま健康な人が片方に多く入ることはある。だから推定値は真の値のまわりで**ばらつく**。

    | ランダム化が防ぐもの | ランダム化が防がないもの |
    |---|---|
    | **系統的な偏り**（交絡によるズレ。何回やっても同じ向きにズレる） | **偶然のばらつき**（標本誤差。やるたびに違う値が出る） |

    観察研究の +9.4 は**系統的な偏り**で、何度やっても同じ向きに出る。
    RCTの +0.5 は**偶然のばらつき**で、やり直せば符号も変わる。
    **この2つは別物である。**偶然のばらつきのほうは、第6〜7回でやった標本誤差そのもので、
    **人数を増やせば小さくなる。**

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 384" role="img" aria-labelledby="dgt dgd" style="width:100%;height:auto;max-width:720px;display:block;margin:0.8em auto" font-family="system-ui,-apple-system,'Hiragino Sans','Yu Gothic',Meiryo,sans-serif" font-size="13"><title id="dgt">観察研究とRCT ―― ランダム化は矢印を1本切る</title><desc id="dgd">左は観察研究。健康志向が「サプリを飲むかどうか」と「健康」の両方に矢印を出しているので、飲んだ人と飲まない人の差にはサプリの効果と健康志向の差が混ざってしまう。右はRCT。くじ引きが飲むかどうかを決めるので、健康志向からサプリへの矢印が切れる。だから2群の差から、サプリの因果効果を偏りなく推定できる。ただし偶然のばらつきは残る。</desc><text x="0.0" y="28.0" font-size="13.5" text-anchor="start" font-weight="bold" fill="currentColor" fill-opacity="1.0">ランダム化が切るのは、この1本だけ</text><text x="10.0" y="60.0" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" fill-opacity="1.0">① 観察研究（本人が飲むかどうかを決める）</text><rect x="100.0" y="85.0" width="150.0" height="46.0" rx="6" ry="6" fill="#ef6c00" fill-opacity="0.12" stroke="#ef6c00" stroke-width="1" stroke-opacity="0.7"/><text x="175.0" y="104.0" font-size="12.5" text-anchor="middle" font-weight="bold" fill="#ef6c00" fill-opacity="1.0">健康志向</text><text x="175.0" y="122.0" font-size="10.5" text-anchor="middle" fill="currentColor" fill-opacity="0.7">（交絡）</text><rect x="15.0" y="193.0" width="124.0" height="46.0" rx="6" ry="6" fill="#5c6bc0" fill-opacity="0.12" stroke="#5c6bc0" stroke-width="1" stroke-opacity="0.7"/><text x="77.0" y="216.0" font-size="12.5" text-anchor="middle" font-weight="bold" fill="#5c6bc0" fill-opacity="1.0">サプリを飲む</text><rect x="211.0" y="193.0" width="124.0" height="46.0" rx="6" ry="6" fill="#00897b" fill-opacity="0.12" stroke="#00897b" stroke-width="1" stroke-opacity="0.7"/><text x="273.0" y="216.0" font-size="12.5" text-anchor="middle" font-weight="bold" fill="#00897b" fill-opacity="1.0">健康</text><line x1="129.0" y1="126.0" x2="89.0" y2="190.0" stroke="#ef6c00" stroke-width="2" stroke-opacity="0.9"/><polygon points="89.0,190.0 90.2,181.1 96.5,185.0" fill="#ef6c00" fill-opacity="0.9"/><line x1="221.0" y1="126.0" x2="261.0" y2="190.0" stroke="#ef6c00" stroke-width="2" stroke-opacity="0.9"/><polygon points="261.0,190.0 253.5,185.0 259.8,181.1" fill="#ef6c00" fill-opacity="0.9"/><line x1="141.0" y1="216.0" x2="209.0" y2="216.0" stroke="#5c6bc0" stroke-width="2" stroke-opacity="0.9"/><polygon points="209.0,216.0 200.8,219.7 200.8,212.3" fill="#5c6bc0" fill-opacity="0.9"/><text x="175.0" y="206.0" font-size="11" text-anchor="middle" fill="currentColor" fill-opacity="0.75">効果 0</text><line x1="360.0" y1="50.0" x2="360.0" y2="330.0" stroke="currentColor" stroke-width="1" stroke-opacity="0.18"/><text x="390.0" y="60.0" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" fill-opacity="1.0">② RCT（くじ引きで決める）</text><rect x="480.0" y="85.0" width="150.0" height="46.0" rx="6" ry="6" fill="#ef6c00" fill-opacity="0.12" stroke="#ef6c00" stroke-width="1" stroke-opacity="0.7"/><text x="555.0" y="104.0" font-size="12.5" text-anchor="middle" font-weight="bold" fill="#ef6c00" fill-opacity="1.0">健康志向</text><text x="555.0" y="122.0" font-size="10.5" text-anchor="middle" fill="currentColor" fill-opacity="0.7">（交絡）</text><rect x="395.0" y="193.0" width="124.0" height="46.0" rx="6" ry="6" fill="#5c6bc0" fill-opacity="0.12" stroke="#5c6bc0" stroke-width="1" stroke-opacity="0.7"/><text x="457.0" y="216.0" font-size="12.5" text-anchor="middle" font-weight="bold" fill="#5c6bc0" fill-opacity="1.0">サプリを飲む</text><rect x="591.0" y="193.0" width="124.0" height="46.0" rx="6" ry="6" fill="#00897b" fill-opacity="0.12" stroke="#00897b" stroke-width="1" stroke-opacity="0.7"/><text x="653.0" y="216.0" font-size="12.5" text-anchor="middle" font-weight="bold" fill="#00897b" fill-opacity="1.0">健康</text><line x1="509.0" y1="126.0" x2="469.0" y2="190.0" stroke="#ef6c00" stroke-width="2" stroke-opacity="0.25" stroke-dasharray="5 4"/><line x1="475.0" y1="144.0" x2="503.0" y2="174.0" stroke="#c62828" stroke-width="3" stroke-opacity="0.95"/><line x1="503.0" y1="144.0" x2="475.0" y2="174.0" stroke="#c62828" stroke-width="3" stroke-opacity="0.95"/><text x="445.0" y="166.0" font-size="11.5" text-anchor="end" font-weight="bold" fill="#c62828" fill-opacity="1.0">切れる</text><line x1="601.0" y1="126.0" x2="641.0" y2="190.0" stroke="#ef6c00" stroke-width="2" stroke-opacity="0.9"/><polygon points="641.0,190.0 633.5,185.0 639.8,181.1" fill="#ef6c00" fill-opacity="0.9"/><line x1="521.0" y1="216.0" x2="589.0" y2="216.0" stroke="#5c6bc0" stroke-width="2" stroke-opacity="0.9"/><polygon points="589.0,216.0 580.8,219.7 580.8,212.3" fill="#5c6bc0" fill-opacity="0.9"/><text x="555.0" y="206.0" font-size="11" text-anchor="middle" fill="currentColor" fill-opacity="0.75">効果 0</text><rect x="395.0" y="280.0" width="124.0" height="40.0" rx="6" ry="6" fill="#c62828" fill-opacity="0.12" stroke="#c62828" stroke-width="1" stroke-opacity="0.7"/><text x="457.0" y="300.0" font-size="12.5" text-anchor="middle" font-weight="bold" fill="#c62828" fill-opacity="1.0">くじ引き</text><line x1="457.0" y1="280.0" x2="457.0" y2="242.0" stroke="#c62828" stroke-width="2" stroke-opacity="0.9"/><polygon points="457.0,242.0 460.7,250.2 453.3,250.2" fill="#c62828" fill-opacity="0.9"/><text x="16.0" y="272.0" font-size="11" text-anchor="start" fill="currentColor" fill-opacity="0.9">飲んだ人の健康 − 飲まない人の健康</text><text x="16.0" y="290.0" font-size="11.5" text-anchor="start" font-weight="bold" fill="#c62828" fill-opacity="1.0">＝ サプリの効果 ＋ 健康志向の差</text><text x="16.0" y="310.0" font-size="11" text-anchor="start" fill="#c62828" fill-opacity="0.9">2つを分けられない（交絡）</text><text x="0.0" y="352.0" font-size="11.5" text-anchor="start" fill="currentColor" fill-opacity="0.95">くじ引きは健康志向を見ないので、2つの群の健康志向は平均的にそろう。だから2群の差から、サプリの因果効果を偏りなく推定できる。ただし偶然のばらつきは残る。</text><text x="0.0" y="378.0" font-size="11" text-anchor="start" fill="currentColor" fill-opacity="0.7">（第6〜7回は「独立が崩れると推測が壊れる」だった。因果推論は逆に、独立を自分で作り出して使う。）</text></svg>

!!! quote "今期の糸がここでも"
    第6〜7回は「独立が崩れると推測が壊れる」だった。因果推論はその逆を積極的に使う ―― **ランダム化で“処置と交絡の独立”を人工的に作り出す**ことで因果を取り出す。独立は、壊れると困るだけでなく、自分で作り出せれば強力な武器になる。

???+ note "【発展】導出②：ランダム化はなぜ効くのか ―― 独立性を「作る」"

    観測できるのは、次の2つの平均だけである。

    $$E[Y \mid T=1] \qquad E[Y \mid T=0]$$

    導出①の定義より、$T=1$ の人では $Y = Y(1)$、$T=0$ の人では $Y = Y(0)$ なので、

    $$E[Y \mid T=1] - E[Y \mid T=0] = E[Y(1) \mid T=1] - E[Y(0) \mid T=0]$$

    ここまでは、ただの書き換えである。ほしいのは $E[Y(1)] - E[Y(0)]$ なのに、右辺には条件 $\mid T=1$、$\mid T=0$ がついたままだ。「飲んだ人の中での $Y(1)$ の平均」は、「全員の $Y(1)$ の平均」とは限らない。

    ここでくじ引きの出番になる。$T$ をくじで決めると、**健康志向のような交絡と独立になるだけでなく、
    「飲んだ場合／飲まなかった場合の結果」そのもの**、つまり潜在結果 $(Y(0), Y(1))$ とも **独立**になる。
    くじは、その人の何も見ていないからである。独立なら条件をつけても平均は変わらないので、

    $$E[Y(1) \mid T=1] = E[Y(1)] \qquad E[Y(0) \mid T=0] = E[Y(0)]$$

    **独立を使ったのは、この1行だけである。** ここだけが、くじで決めたという事実を必要としている。これを代入すると、

    $$E[Y \mid T=1] - E[Y \mid T=0] = E[Y(1)] - E[Y(0)] = \tau$$

    左辺は観測できる。右辺は観測できないはずの平均因果効果である。RCTが因果を示せるのは、この1行のためだ。

    !!! warning "🔴 この式は「期待値」の話である ―― 手元の平均の差とは別"
        上の $E[\;\cdot\;]$ は**期待値**、つまり「同じ実験を無限に繰り返したときの平均」である。
        実際に1回やって得られるのは**標本平均の差**で、これは期待値のまわりで**ばらつく**。

        | | 意味 | 真の効果とのずれ |
        |---|---|---|
        | $E[Y\mid T=1]-E[Y\mid T=0]$ | 理論上の期待値 | **ずれない**（＝ $\tau$） |
        | 実際の2群の平均の差 | 1回の実験で出た数 | **偶然のぶんだけずれる** |

        だから「RCTなら必ず真の効果が出る」のではない。
        **何度もやれば平均して真の効果になる**、というのがランダム化の意味である。
        1回ぶんのずれの大きさを測る道具が、第6〜7回の標準誤差と信頼区間だった。

    **数値で確かめる**：この回のシミュレーション（真の効果は 0）では、RCTの群間差は **+0.52**。くじで割り当てた2群の健康志向は **≈0.00 と −0.06** でそろっている。

    !!! warning "効いてくるのは、データの見た目ではなく研究の設計"
        上の代入が許されるのは、$T$ を**くじで決めたと分かっているから**である。
        手元のデータを眺めて「2群が似ているから独立だろう」と判断することはできない。
        **測った変数**がそろっているかは調べられる。だが似て見えても、
        **測っていない**交絡までそろっている保証はどこにもない。

        独立性は、データを取る**前**の設計（ランダム化）によって作られる。式の条件を満たしているかどうかは、データの中身ではなく、**どうやってそのデータを取ったか**で決まる。ここを取り違えると、「表を見比べたら似ていたので因果と言える」という誤りに落ちる。

    **使った数学**：条件付き期待値の定義と、独立なら条件付き期待値が元の期待値に等しいこと（第2回）。

???+ note "【発展】導出③：ランダム化しないと何が残るか ―― バイアスの正体"

    くじを使わない場合、導出②の独立性は成り立たない。それでも書き換えだけは進められる。$E[Y(0) \mid T=1]$（**飲んだ人が、もし飲まなかったら**どうだったか）を足して引くと、

    $$E[Y \mid T=1] - E[Y \mid T=0] = \Big( E[Y(1) \mid T=1] - E[Y(0) \mid T=1] \Big) + \Big( E[Y(0) \mid T=1] - E[Y(0) \mid T=0] \Big)$$

    第1項は「飲んだ人における因果効果」。第2項が **選択バイアス**である。
    （🔴 ここでいう選択バイアスは、**飲む人と飲まない人がもともと違っていた**ことで生じる偏りを指す。
    §1でやった**交絡による偏りの一例**である。§5に出てくる「対象の集め方の偏り」とは別物なので注意。）第2項をよく見ると、どちらも $Y(0)$ ―― つまり**誰も飲まなかった世界**での結果だ。処置と関係なく、飲む人と飲まない人がもともとどれだけ違っていたかを表している。

    $T$ が潜在結果と独立なら、第2項は 0 になる。さらに第1項（飲んだ人の中での因果効果）も
    **全員の平均因果効果 $\tau$ と一致する**ので、導出②に戻る。独立でなければ、**観測される2群の差は「サプリを飲んだ人における平均因果効果」と「選択バイアス」の和**になる。
    （全員に対する平均因果効果ではない点に注意。）

    **数値で確かめる**：第3節の世界では、健康は $50 + 8 \times (健康志向) + 誤差$ で決まり、サプリの効果は 0 だった。飲んだ群と飲まない群の健康志向の差は $0.58 - (-0.61) = 1.19$ なので、選択バイアスは $8 \times 1.19 = +9.5$。観察データの差 **+9.4** とほぼ一致する（残りのずれは誤差項のばらつき）。

    効果が 0 なのに差が出たのではない。**差の全部がバイアスだった**のである。第3節のシミュレーションは、この式の第2項を数値で見せたものだ。

    **使った数学**：期待値の線形性（同じ量を足して引く）。第2回の条件付き期待値。

---

## 5. 観察研究はダメなのか ―― いや、注意して使う

!!! success "観察研究でも因果に迫れることがある"
    ここまでRCTの強さを見てきたので、「観察研究は信用できない」と思えたかもしれない。そうではない。

    年齢・性別・所得・既往症といった**交絡になりそうな要因を測っておき、その影響を統計的に調整する**
    ことで、因果効果に迫る方法がある。**次回（第11回）でやる「統制」がまさにそれである。**

    🔴 **ただし限界がはっきりしている。**調整できるのは**測った**要因だけで、
    **測っていない**交絡の影響は残る。RCTが強いのは、くじが**測っていない要因まで**そろえてくれるからだった。

    そして現実には、**RCTができない問いのほうが多い。**
    「20年間タバコを吸う／吸わない」をくじで割り当てることは、できないし、してはいけない。
    **だから観察研究を、限界を承知で使う。**交絡を疑い、できる限り調整する（→第11回）。

もう一つの罠が **標本抽出の偏り（サンプリング・バイアス）**である。
調べる相手の集め方そのものが偏っていると、何を比べても歪む
（導出③の「選択バイアス」＝もともとの違い、とは別の話である）。RCTの **盲検・プラセボ**（偽薬）は、「飲んでいる」という意識自体の影響を消す工夫だ。

!!! note "因果を見抜く問い"
    「Xをした人はYだった」と聞いたら問う ―― **「Xをした人としなかった人は、他の点でそろっている？」「くじで決めた？ それとも本人が選んだ？」**。本人が選んだなら、その差は交絡かもしれない。

---

## 6. 実際の研究では ―― RCTは「因果推論」の一部

ここまでの話は教室用の作り話ではない。**同じ設計の研究が実際に行われている。**

### 本当にあったサプリのRCT

§1で出したサプリの話に、ほぼそのままの研究がある。**VITAL試験**（Manson et al., *New England Journal of Medicine*, 2019）。

| | 中身 |
|---|---|
| 参加者 | **25,871人**（50歳以上の男性・55歳以上の女性） |
| 割り当て | ビタミンD（1日2000 IU）／**プラセボ**をくじで決める |
| 追跡 | 中央値 **5.3年** |

| 結果 | ビタミンD群 | プラセボ群 | ハザード比（95%信頼区間） | p値 |
|---|---:|---:|---|---:|
| がんの発症 | 793人 | 824人 | 0.96（0.88〜1.06） | **0.47** |
| 主要な心血管イベント | 396人 | 409人 | 0.97（0.85〜1.12） | **0.69** |

🔴 **どちらも有意ではなかった。**つまり「予防効果があるとは言えなかった」。

!!! note "第8回・第9回とつながっている"
    信頼区間 0.88〜1.06 は **1をまたいでいる**。ハザード比の1は「差がない」を意味するので、
    これは[第9回](09_effectsize.md)でやった**「区間が差ゼロをまたぐ → 有意でない」と同じこと**である。
    p = 0.47 もそれと一致している。**同じ条件を2通りに言っているだけ**だった。

    そして 25,871人・5.3年という規模でも**効果が出ないことはある。**
    「有意でない」は「効果がないと証明された」ではない、という第9回の注意もここで効く。

### 教育のRCT

生成AIを使った学習についてもRCTが行われている。ハーバード大学の物理の授業で、
**くじで「AIチューターで学ぶ」「教室でアクティブラーニングで学ぶ」に割り当て**、
翌週に役割を入れ替えて比較した研究がある（Kestin et al., *Scientific Reports*, 2025）。
この研究では**AIチューター側のほうが学習到達度が高かった**と報告されている。

!!! warning "ただし、この結果をそのまま一般化してはいけない"
    参加したのは**ハーバード大学の、ある1つの物理の授業の受講生**である。
    §5で見たとおり、**調べる相手の集め方が偏っていれば、何を比べても歪む。**
    「大学生一般でそうなる」とは、この研究だけからは言えない。

    （この研究の人数は**報道と論文で食い違っている**。報道は194人と書くが、
    論文の事後テストの人数は142人と174人である。**人数は原著を見て確かめること。**
    こういう食い違いは、ニュースで研究を読むときに実際によく起きる。）

### RCTは因果推論の「一部」である

ここで全体の地図を示しておく。**RCTは因果を調べる方法の全部ではなく、その中の一つの設計**である。

```
統計的因果推論
├── 実験研究 ────── RCT・A/Bテスト          ← 今日（第10回）
└── 観察研究 ────┬─ 回帰による調整（統制）   ← 次回（第11回）
                 ├─ 傾向スコア
                 ├─ 操作変数法
                 └─ 差の差法・回帰不連続デザイン
```

知りたいものはどちらも同じで、§2で見た**平均因果効果**である。

$$\tau = E[Y(1) - Y(0)]$$

違うのは**それを取り出せる条件をどう用意するか**の一点だけ。

| | 条件 | どうやって用意するか |
|---|---|---|
| **RCT** | $(Y(1), Y(0)) \perp T$ | **くじで作る**（設計の段階で手に入る） |
| **観察研究** | $(Y(1), Y(0)) \perp T \mid X$ | **仮定する**（交絡 $X$ を測って調整する） |

$\perp$ は「独立」の記号である（第6回）。上の行は「**結果の出方と、処置を受けるかどうかが無関係**」、
下の行は「**交絡 $X$ をそろえた中でなら無関係**」と読む。

🔴 **下は仮定であって、確かめられない。**
測っていない交絡が残っていれば崩れる。RCTが強いのは、上を**仮定ではなく事実として作れる**からだった。
次回（第11回）は、その仮定を置いたうえで何ができるかをやる。

!!! example "ノートの §4.5 で、実際に両方を計算している"
    「では観察研究でも、交絡を回帰に入れてしまえばいいのでは？」という問いは当然わいてくる。
    **Colabノートの §4.5 でそれをやっている。**交絡（健康志向）を説明変数に入れた重回帰である。

    $$\text{健康} = \beta_0 + \beta_1 \cdot \text{サプリ} + \beta_2 \cdot \text{健康志向} + \varepsilon$$

    結果は **ノートを自分で動かして確かめること**（課題B1で引用する数値はそこから取る）。
    先に言ってしまうと、**観察研究でも調整すれば真の値（0）にかなり近づく。**

    🔴 **それでもRCTが要る理由も、同じセルに書いてある。**
    このシミュレーションは**交絡が「健康志向」1つだけだと私たちが知っていて、
    しかもそれを完全に測れている**から、うまくいっただけである。
    現実には、**測り漏らした交絡があるかどうかを確かめる方法がない。**

---

## 今日のまとめ

| ポイント | 中身 |
|---|---|
| 因果 | 反事実（同じ人の“した世界 vs しない世界”）の比較。本来は観測できない |
| 交絡 | 原因候補と結果の両方に影響する隠れ要因。観察研究で効果を捏造する |
| RCT | くじ引きで処置を割当→処置と交絡が**独立**に→**因果効果を偏りなく推定できる**（偶然のばらつきは残る） |
| 観察研究 | RCTが無理なときに使うが、交絡・標本抽出の偏りを疑い調整が必要 |

---

## 今日の課題（Moodle提出）

**配点：100点（選択40点 ＋ 記述60点）／ 提出先：Moodle ／ 提出期限：次回授業の開始時刻まで**

第10回のColabノート `10_causal.ipynb` を上から実行し、結果を見たうえで答えること。

---

### パートA：選択問題（各10点 ×4＝40点）

**A1.** 「サプリを飲んでいる人は健康だった」という観察結果から「サプリが健康にする」と結論できないのはなぜか？

- (ア) サンプルサイズが小さすぎるから
- (イ) サプリを自分から飲む人は健康志向が高いなど、交絡の可能性があるから
- (ウ) 健康は数値化できないから

**A2.** 「交絡（confounder）」の説明として正しいのは？

- (ア) 原因の候補と結果の両方に影響する、隠れた第三の要因
- (イ) 標本を取り直すたびに変わる偶然のばらつき
- (ウ) 検定を繰り返すことで増える偽陽性

**A3.** RCT（ランダム化比較試験）が因果を示せる理由として最も適切なのは？

- (ア) サンプルサイズを必ず大きくするから
- (イ) くじ引きで処置を割り当てるので、処置が交絡（健康志向など）と独立になり、2群がそろうから
- (ウ) p値が必ず小さくなるから

**A4.** Colabのシミュレーションで、サプリの本当の効果は0だった。観察研究とRCTの推定結果はどうなったか？

- (ア) 観察もRCTも、ほぼ0だった
- (イ) 観察では大きな正の効果（+9程度）に見えたが、RCTではほぼ0だった
- (ウ) 観察ではほぼ0、RCTでは大きな効果に見えた

---

### パートB：記述問題（AIフィードバック対象・60点）

**B1.（30点）** Colabのシミュレーションで、サプリの効果は本当はゼロなのに、観察データでは「飲んだ人のほうが健康」に見えた。**なぜそうなったのか**を、「交絡」「健康志向」「（処置と交絡の）独立」という言葉を使って**150〜250字程度**で説明しなさい。また、RCTではなぜ**真の効果（0）に近い推定値**が得られたのかも述べること。

**B2.（30点）** 次の主張から1つ選び、**それが因果と言えるか／言えないか**を判断し、理由を書きなさい。さらに、**因果を確かめるにはどんな調べ方（RCT or 工夫した観察）が必要か**を述べなさい。

- (a)「朝食を食べる子どもは成績が良い。だから朝食を食べさせれば成績が上がる」
- (b)「ある塾に通った生徒は合格率が高い。だからその塾は効果がある」
- (c)「よく運動する高齢者は健康だ。だから運動は健康に良い」

> ヒント：選んだ主張で「処置をした人としなかった人が、他の点でそろっているか？」「本人が選んだのか、くじか？」を考える。倫理的・現実的にRCTが難しい場合はそれも指摘してよい。

> 🔴 **【B1】Colabが出した数値を1つ以上引用すること。**（2026年12月8日に追加）
> 引ける量の例：観察データで見えた差と、RCTで得られた差
> **ここには値を書かない。自分の画面に出た値を使うこと。**
> 数値がないときは観点③（根拠・6点）で引く。統計学Ⅰのような上限（24点）はかけない。

> 文字数の目安：B1・B2あわせて 300〜500字。コピペ・引き写しは評価しない。**自分の言葉**で書くこと。
>
> **字数は目安です。多少の過不足で減点はしません。**見るのは、**設問が挙げた要素**が書けているかどうかです。ただし要素が抜けていれば、その分は引きます。


!!! abstract "次回予告"
    第11回「交絡と疑似相関」。今日の交絡をさらに深掘り。「アイスと水難事故」――統制（調整）で見かけの相関を見破る。全体と層別で結論が逆転する **シンプソンのパラドックス**。そして「何でも統制すればよい」わけではないこと（コライダーの罠）。