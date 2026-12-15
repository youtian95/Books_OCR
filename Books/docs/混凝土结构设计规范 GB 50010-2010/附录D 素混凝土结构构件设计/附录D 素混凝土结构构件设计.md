# 附录 D 素混凝土结构构件设计

D.1 一般规定

D.1.1 素混凝土构件主要用于受压构件。素混凝土受弯构件仅允许用于卧置在地基上以及不承受活荷载的情况。

D.1.2 素混凝土结构构件应进行正截面承载力计算；对承受局部荷载的部位尚应进行局部受压承载力计算。

D.1.3 素混凝土墙和柱的计算长度  $ l_{0} $  可按下列规定采用：

1 两端支承在刚性的横向结构上时，取  $ l_{0}=H $ ;

2 具有弹性移动支座时，取  $ l_{0}=1.25H \sim 1.50H $ ;

3 对自由独立的墙和柱，取  $ l_{0}=2H $  。

此处，H 为墙或柱的高度，以层高计。

D.1.4 素混凝土结构伸缩缝的最大间距，可按表 D.1.4 的规定采用。

整片的素混凝土墙壁式结构，其伸缩缝宜做成贯通式，将基础断开。

<div style="text-align: center;">表 D.1.4 素混凝土结构伸缩缝最大间距（m）</div>



<table border=1 style='margin: auto; width: max-content;'><tr><td style='text-align: center;'>结构类别</td><td style='text-align: center;'>室内或土中</td><td style='text-align: center;'>露天</td></tr><tr><td style='text-align: center;'>装配式结构</td><td style='text-align: center;'>40</td><td style='text-align: center;'>30</td></tr><tr><td style='text-align: center;'>现浇结构（配有构造钢筋）</td><td style='text-align: center;'>30</td><td style='text-align: center;'>20</td></tr><tr><td style='text-align: center;'>现浇结构（未配构造钢筋）</td><td style='text-align: center;'>20</td><td style='text-align: center;'>10</td></tr></table>

D.2 受压构件

D.2.1 素混凝土受压构件，当按受压承载力计算时，不考虑受拉区混凝土的工作，并假定受压区的法向应力图形为矩形，其应力值取素混凝土的轴心抗压强度设计值，此时，轴向力作用点与受压区混凝土合力点相重合。

素混凝土受压构件的受压承载力应符合下列规定：

1 对称于弯矩作用平面的截面

$$ N\leqslant\varphi f_{\mathrm{c c}}A_{\mathrm{c}}^{\prime} \tag{D.2.1-1} $$

受压区高度 x 应按下列条件确定：

$$ e_{c}=e_{0} \tag{D.2.1-2} $$

此时，轴向力作用点至截面重心的距离  $ e_{0} $  尚应符合下列要求：

$$ e_{0}\leqslant0.9y_{0}^{\prime} \tag{D.2.1-3} $$

2 矩形截面（图 D.2.1）

$$ N\leqslant\varphi f_{\mathrm{cc}}b(h-2e_{0}) \tag{D.2.1-4} $$

式中：N——轴向压力设计值；

 $ \varphi $ ——素混凝土构件的稳定系数，按表 D.2.1 采用；

 $ f_{cc} $ ——素混凝土的轴心抗压强度设计值，按本规范表4.1.4-1规定的混凝土轴心抗压强度设计值 $ f_{c} $ 值乘以系数0.85取用；

 $ A_{c}^{\prime} $ ——混凝土受压区的面积；

 $ e_{c} $ ——受压区混凝土的合力点至截面重心的距离；

 $ y_{0}^{\prime} $  ——截面重心至受压区边缘的距离；

b——截面宽度；

h——截面高度。

当按公式(D.2.1-1)或公式(D.2.1-4)计算时，对 $ e_{0} $ 不小于 $ 0.45y_{0}^{\prime} $ 的受压构件，应在混凝土受拉区配置构造钢筋。其配筋率不应少于构件截面面积的0.05%。但当符合本规范公式(D.2.2-1)或公式(D.2.2-2)的条件时，可不配置此项构造钢筋。

<div style="text-align: center;">表 D.2.1 素混凝土构件的稳定系数  $ \varphi $ </div>



<table border=1 style='margin: auto; width: max-content;'><tr><td style='text-align: center;'>\(l_{0}/b\)</td><td style='text-align: center;'>\(\lt 4\)</td><td style='text-align: center;'>4</td><td style='text-align: center;'>6</td><td style='text-align: center;'>8</td><td style='text-align: center;'>10</td><td style='text-align: center;'>12</td><td style='text-align: center;'>14</td><td style='text-align: center;'>16</td><td style='text-align: center;'>18</td><td style='text-align: center;'>20</td><td style='text-align: center;'>22</td><td style='text-align: center;'>24</td><td style='text-align: center;'>26</td><td style='text-align: center;'>28</td><td style='text-align: center;'>30</td></tr><tr><td style='text-align: center;'>\(l_{0}/i\)</td><td style='text-align: center;'>\(\lt 14\)</td><td style='text-align: center;'>14</td><td style='text-align: center;'>21</td><td style='text-align: center;'>28</td><td style='text-align: center;'>35</td><td style='text-align: center;'>42</td><td style='text-align: center;'>49</td><td style='text-align: center;'>56</td><td style='text-align: center;'>63</td><td style='text-align: center;'>70</td><td style='text-align: center;'>76</td><td style='text-align: center;'>83</td><td style='text-align: center;'>90</td><td style='text-align: center;'>97</td><td style='text-align: center;'>104</td></tr><tr><td style='text-align: center;'>\(\varphi\)</td><td style='text-align: center;'>1.00</td><td style='text-align: center;'>0.98</td><td style='text-align: center;'>0.96</td><td style='text-align: center;'>0.91</td><td style='text-align: center;'>0.86</td><td style='text-align: center;'>0.82</td><td style='text-align: center;'>0.77</td><td style='text-align: center;'>0.72</td><td style='text-align: center;'>0.68</td><td style='text-align: center;'>0.63</td><td style='text-align: center;'>0.59</td><td style='text-align: center;'>0.55</td><td style='text-align: center;'>0.51</td><td style='text-align: center;'>0.47</td><td style='text-align: center;'>0.44</td></tr></table>

注：在计算  $ l_{0}/b $  时，b 的取值：对偏心受压构件，取弯矩作用平面的截面高度；对轴心受压构件，取截面短边尺寸。

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl//6505bc93-8679-48a1-8b0a-c3e0c67d1bed/markdown_21/imgs/img_in_image_box_143_95_651_285.jpg?authorization=bce-auth-v1%2FALTAKzReLNvew3ySINYJ0fuAMN%2F2026-01-11T12%3A59%3A08Z%2F-1%2F%2F365d514bdc8ebe01ea5cf12102c956a93cab3038be4d32390c13ceba781644d1" alt="Image" width="65%" /></div>


<div style="text-align: center;">图 D.2.1 矩形截面的素混凝土受压构件受压承载力计算   1—重心；2—重心线</div>


D.2.2 对不允许开裂的素混凝土受压构件（如处于液体压力下的受压构件、女儿墙等），当  $ e_{0} $  不小于  $ 0.45y_{0}^{\prime} $  时，其受压承载力应按下列公式计算：

1 对称于弯矩作用平面的截面

$$ N\leqslant\varphi\frac{\gamma f_{\mathrm{ct}}A}{\frac{e_{0}A}{W}-1} \tag{D.2.2-1} $$

2 矩形截面

$$ N\leqslant\varphi\frac{\gamma f_{\mathrm{ct}}bh}{\frac{6e_{0}}{h}-1} \tag{D.2.2-2} $$

式中： $ f_{ct} $  ——素混凝土轴心抗拉强度设计值，按本规范表4.1.4-2规定的混凝土轴心抗拉强度设计值 $ f_{t} $ 值乘以系数0.55取用；

γ——截面抵抗矩塑性影响系数，按本规范第7.2.4条取用；

W——截面受拉边缘的弹性抵抗矩；

A——截面面积。

D.2.3 素混凝土偏心受压构件，除应计算弯矩作用平面的受压承载力外，尚应按轴心受压构件验算垂直于弯矩作用平面的受压承载力。此时，不考虑弯矩作用，但应考虑稳定系数  $ \varphi $  的影响。

D.3 受弯构件

D.3.1 素混凝土受弯构件的受弯承载力应符合下列规定：

1 对称于弯矩作用平面的截面

 $$ M\leqslant\gamma f_{\mathrm{ct}}W \tag{D.3.1-1} $$

2 矩形截面

 $$ M\leqslant\frac{\gamma f_{ct}bh^{2}}{6} \tag{D.3.1-2} $$

式中：M——弯矩设计值。

D.4 局部构造钢筋

D.4.1 素混凝土结构在下列部位应配置局部构造钢筋：

1 结构截面尺寸急剧变化处；

2 墙壁高度变化处（在不小于1m范围内配置）；

3 混凝土墙壁中洞口周围。

注：在配置局部构造钢筋后，伸缩缝的间距仍应按本规范表 D.1.4 中未配构造钢筋的现浇结构采用。

D.5 局部受压

D.5.1 素混凝土构件的局部受压承载力应符合下列规定：

1 局部受压面上仅有局部荷载作用

 $$ F_{l}\leqslant\omega\beta_{l}f_{\mathrm{c c}}A_{l} \tag{D.5.1-1} $$

2 局部受压面上尚有非局部荷载作用

 $$ F_{l}\leqslant\omega\beta_{l}(f_{cc}-\sigma)A_{l} \tag{D.5.1-2} $$

式中： $ F_{l} $ ——局部受压面上作用的局部荷载或局部压力设计值；

 $ A_{l} $ ——局部受压面积；

 $ \omega $ ——荷载分布的影响系数：当局部受压面上的荷载为均

匀分布时，取  $ \omega=1 $ ；当局部荷载为非均匀分布时（如梁、过梁等的端部支承面），取  $ \omega=0.75 $ ；

 $ \sigma $ ——非局部荷载设计值产生的混凝土压应力；

 $ \beta_{l} $ ——混凝土局部受压时的强度提高系数，按本规范公式（6.6.1-2）计算。
