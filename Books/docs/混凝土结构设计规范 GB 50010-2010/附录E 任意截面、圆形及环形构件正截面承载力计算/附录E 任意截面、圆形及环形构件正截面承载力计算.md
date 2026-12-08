# 附录 E 任意截面、圆形及环形构件正截面承载力计算

E.0.1 任意截面钢筋混凝土和预应力混凝土构件，其正截面承载力可按下列方法计算：

1 将截面划分为有限多个混凝土单元、纵向钢筋单元和预应力筋单元（图 E.0.1a），并近似取单元内应变和应力为均匀分布，其合力点在单元重心处；

2 各单元的应变按本规范第 6.2.1 条的截面应变保持平面的假定由下列公式确定（图 E.0.1b）：

 $$ \varepsilon_{\mathrm{c}i}=\phi_{\mathrm{u}}\left[(x_{\mathrm{c}i}\sin\theta+y_{\mathrm{c}i}\cos\theta)-r\right] $$ 

 $$ \varepsilon_{sj}=-\phi_{u}\big[(x_{sj}\sin\theta+y_{sj}\cos\theta)-r\big] $$ 

 $$ \varepsilon_{\mathrm{p k}}=-\phi_{\mathrm{u}}\big[(x_{\mathrm{p k}}\sin\theta+y_{\mathrm{p k}}\cos\theta)-r\big]+\varepsilon_{\mathrm{p0k}} $$ 

3 截面达到承载能力极限状态时的极限曲率  $ \phi_{u} $  应按下列两种情况确定：

1）当截面受压区外边缘的混凝土压应变  $ \varepsilon_{c} $  达到混凝土极限压应变  $ \varepsilon_{cu} $  且受拉区最外排钢筋的应变  $ \varepsilon_{s1} $  小于 0.01 时，应按下列公式计算：

 $$ \phi_{\mathrm{u}}=\frac{\varepsilon_{\mathrm{c u}}}{x_{\mathrm{n}}} $$ 

2）当截面受拉区最外排钢筋的应变  $ \varepsilon_{s1} $  达到 0.01 且受压区外边缘的混凝土压应变  $ \varepsilon_{c} $  小于混凝土极限压应变  $ \varepsilon_{cu} $  时，应按下列公式计算：

 $$ \phi_{\mathrm{u}}=\frac{0.01}{h_{01}-x_{\mathrm{n}}} $$ 

4 混凝土单元的压应力和普通钢筋单元、预应力筋单元的应力应按本规范第6.2.1条的基本假定确定；

5 构件正截面承载力应按下列公式计算（图 E.0.1）：

 $$ N\leqslant\sum_{i=1}^{l}\sigma_{\mathrm{c}i}A_{\mathrm{c}i}-\sum_{j=1}^{m}\sigma_{\mathrm{s}j}A_{\mathrm{s}j}-\sum_{k=1}^{n}\sigma_{\mathrm{p}k}A_{\mathrm{p}k} $$ 

 $$ M_{\mathrm{x}}\leqslant\sum_{i=1}^{l}\sigma_{\mathrm{c}i}A_{\mathrm{c}i}x_{\mathrm{c}i}-\sum_{j=1}^{m}\sigma_{\mathrm{s}j}A_{\mathrm{s}j}x_{\mathrm{s}j}-\sum_{k=1}^{n}\sigma_{\mathrm{p}k}A_{\mathrm{p}k}x_{\mathrm{p}k} $$ 

 $$ M_{\mathrm{y}}\leqslant\sum_{i=1}^{l}\sigma_{\mathrm{c}i}A_{\mathrm{c}i}y_{\mathrm{c}i}-\sum_{j=1}^{m}\sigma_{\mathrm{s}j}A_{\mathrm{s}j}y_{\mathrm{s}j}-\sum_{k=1}^{n}\sigma_{\mathrm{p}k}A_{\mathrm{p}k}y_{\mathrm{p}k} $$ 

式中：N——轴向力设计值，当为压力时取正值，当为拉力时取负值；

 $ M_{x} $ 、 $ M_{y} $ ——偏心受力构件截面 x 轴、y 轴方向的弯矩设计值：当为偏心受压时，应考虑附加偏心距引起的附加弯矩；轴向压力作用在 x 轴的上侧时  $ M_{y} $  取正值，轴向压力作用在 y 轴的右侧时  $ M_{x} $  取正值；当为偏心受拉时，不考虑附加偏心的影响；

 $ \varepsilon_{ci} $ 、 $ \sigma_{ci} $ ——分别为第i个混凝土单元的应变、应力，受压时取正值，受拉时取应力 $ \sigma_{ci}=0 $ ；序号i为1，2，…，l，此处，l为混凝土单元数；

 $ A_{ci} $ ——第i个混凝土单元面积；

 $ x_{ci} $ 、 $ y_{ci} $ ——分别为第i个混凝土单元重心到y轴、x轴的距离， $ x_{ci} $ 在y轴右侧及 $ y_{ci} $ 在x轴上侧时取正值；

 $ \varepsilon_{sj} $ 、 $ \sigma_{sj} $ ——分别为第j个普通钢筋单元的应变、应力，受拉时取正值，应力 $ \sigma_{sj} $ 应满足本规范公式（6.2.1-6）的条件；序号j为1，2，…，m，此处，m为钢筋单元数；

 $ A_{sj} $ ——第j个普通钢筋单元面积；

 $ x_{sj} $ 、 $ y_{sj} $ ——分别为第j个普通钢筋单元重心到y轴、x轴的距离， $ x_{sj} $ 在y轴右侧及 $ y_{sj} $ 在x轴上侧时取正值； $ \varepsilon_{pk} $ 、 $ \sigma_{pk} $ ——分别为第k个预应力筋单元的应变、应力，受拉

时取正值，应力  $ \sigma_{pk} $  应满足本规范公式（6.2.1-7）的条件，序号 k 为 1，2，…，n，此处，n 为预应力筋单元数；

 $ \varepsilon_{p0k} $  ——第 k 个预应力筋单元在该单元重心处混凝土法向应力等于零时的应变，其值取  $ \sigma_{p0k} $  除以预应力筋的弹性模量，当受拉时取正值； $ \sigma_{p0k} $  按本规范公式（10.1.6-3）或公式（10.1.6-6）计算；

 $ A_{pk} $ ——第 k 个预应力筋单元面积；

 $ x_{pk} $ 、 $ y_{pk} $ ——分别为第k个预应力筋单元重心到y轴、x轴的距离， $ x_{pk} $ 在y轴右侧及 $ y_{pk} $ 在x轴上侧时取正值；

x、y——分别为以截面重心为原点的直角坐标系的两个坐标轴；

r——截面重心至中和轴的距离；

 $ h_{01} $ ——截面受压区外边缘至受拉区最外排普通钢筋之间垂直于中和轴的距离；

 $ \theta $ ——x轴与中和轴的夹角，顺时针方向取正值；

 $ x_{n} $ ——中和轴至受压区最外侧边缘的距离。

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl//6505bc93-8679-48a1-8b0a-c3e0c67d1bed/markdown_26/imgs/img_in_image_box_141_655_384_875.jpg?authorization=bce-auth-v1%2FALTAKzReLNvew3ySINYJ0fuAMN%2F2026-01-11T12%3A59%3A09Z%2F-1%2F%2Faec278151788cca1827d064182c7f398aa838075f4c53c9cfd4f2a203b952650" alt="Image" width="31%" /></div>


<div style="text-align: center;">(a) 截面、配筋及其单元划分</div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl//6505bc93-8679-48a1-8b0a-c3e0c67d1bed/markdown_26/imgs/img_in_image_box_382_677_508_862.jpg?authorization=bce-auth-v1%2FALTAKzReLNvew3ySINYJ0fuAMN%2F2026-01-11T12%3A59%3A09Z%2F-1%2F%2Fc56c87655578729190ab5042f9d2f3d1ec5e51dc7f24cb1d78cfc216c0b79cb5" alt="Image" width="16%" /></div>


<div style="text-align: center;">(b) 应变分布</div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl//6505bc93-8679-48a1-8b0a-c3e0c67d1bed/markdown_26/imgs/img_in_image_box_523_663_659_868.jpg?authorization=bce-auth-v1%2FALTAKzReLNvew3ySINYJ0fuAMN%2F2026-01-11T12%3A59%3A10Z%2F-1%2F%2Fb2c9b61286025f9df10b27f01c32f621aea76b2c0ad9ff419092b3b47d6ab28d" alt="Image" width="17%" /></div>


<div style="text-align: center;">(c) 应力分布</div>


<div style="text-align: center;">图 E.0.1 任意截面构件正截面承载力计算</div>


E.0.2 环形和圆形截面受弯构件的正截面受弯承载力，应按本规范第 E.0.3 条和第 E.0.4 条的规定计算。但在计算时，应在

公式（E.0.3-1）、公式（E.0.3-3）和公式（E.0.4-1）中取等号，并取轴向力设计值 N=0；同时，应将公式（E.0.3-2）、公式（E.0.3-4）和公式（E.0.4-2）中  $ Ne_{i} $  以弯矩设计值 M 代替。

E.0.3 沿周边均匀配置纵向钢筋的环形截面偏心受压构件（图 E.0.3），其正截面受压承载力宜符合下列规定：

1 钢筋混凝土构件

 $$ N\leqslant\alpha\alpha_{1}f_{\mathrm{c}}A+(\alpha-\alpha_{\mathrm{t}})f_{\mathrm{y}}A_{\mathrm{s}} $$ 

 $$ N e_{i}\leqslant\alpha_{1}f_{\mathrm{c}}A\ (r_{1}+r_{2})\ \frac{\sin\pi\alpha}{2\pi}+f_{\mathrm{y}}A_{\mathrm{s}}r_{\mathrm{s}}\ \frac{(\sin\pi\alpha+\sin\pi\alpha_{\mathrm{t}})}{\pi} $$ 

2 预应力混凝土构件

 $$ N\leqslant\alpha\alpha_{1}f_{\mathrm{c}}A-\sigma_{\mathrm{p}0}A_{\mathrm{p}}+\alpha f_{\mathrm{p y}}^{\prime}A_{\mathrm{p}}-\alpha_{\mathrm{t}}(f_{\mathrm{p y}}-\sigma_{\mathrm{p}0})A_{\mathrm{p}} $$ 

 $$ N e_{i}\leqslant\alpha_{1}f_{\mathrm{c}}A\left(r_{1}+r_{2}\right)\frac{\sin\pi\alpha}{2\pi}+f_{\mathrm{p y}}^{\prime}A_{\mathrm{p}}r_{\mathrm{p}}\frac{\sin\pi\alpha}{\pi} $$ 

 $$ +(f_{\mathrm{py}}-\sigma_{\mathrm{p0}})A_{\mathrm{p}}r_{\mathrm{p}}\frac{\sin\pi\alpha_{\mathrm{t}}}{\pi} $$ 

在上述各公式中的系数和偏心距，应按下列公式计算：

 $$ \alpha_{\mathrm{t}}=1-1.5\alpha $$ 

 $$ e_{i}=e_{0}+e_{a} $$ 

式中：A ——环形截面面积；

 $ A_{s} $  ——全部纵向普通钢筋的截面面积；

 $ A_{p} $  ——全部纵向预应力筋的截面面积；

 $ r_{1} $ 、 $ r_{2} $ ——环形截面的内、外半径；

 $ r_{s} $  ——纵向普通钢筋重心所在圆周的半径；

 $ r_{p} $  ——纵向预应力筋重心所在圆周的半径；

 $ e_{0} $  ——轴向压力对截面重心的偏心距；

 $ e_{a} $  ——附加偏心距，按本规范第6.2.5条确定；

α——受压区混凝土截面面积与全截面面积的比值；

 $ \alpha_{t} $  ——纵向受拉钢筋截面面积与全部纵向钢筋截面面

积的比值，当  $ \alpha $  大于 2/3 时，取  $ \alpha_{t} $  为 0。

3 当  $ \alpha $  小于  $ \arccos\left(\frac{2r_{1}}{r_{1}+r_{2}}\right)/\pi $  时，环形截面偏心受压构件可按本规范第 E.0.4 条规定的圆形截面偏心受压构件正截面受压承载力公式计算。

注：本条适用于截面内纵向钢筋数量不少于6根且 $ r_{1}/r_{2} $ 不小于0.5的情况。

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl//6505bc93-8679-48a1-8b0a-c3e0c67d1bed/markdown_28/imgs/img_in_image_box_449_122_669_359.jpg?authorization=bce-auth-v1%2FALTAKzReLNvew3ySINYJ0fuAMN%2F2026-01-11T12%3A59%3A10Z%2F-1%2F%2F5bfd06eddfb5ff0f94897e70b841750c60ecf0493096cec278c230c5e2d7fb5e" alt="Image" width="28%" /></div>


E.0.4 沿周边均匀配置纵向普通钢筋的圆形截面钢筋混凝土偏心受压构件（图 E.0.4），其正截面受压承载力宜符合下列规定：

<div style="text-align: center;">图 E.0.3 沿周边均匀配筋的环形截面</div>


 $$ N\leqslant\alpha\alpha_{1}f_{\mathrm{c}}A\left(1-\frac{\sin2\pi\alpha}{2\pi\alpha}\right)+(\alpha-\alpha_{\mathrm{t}})f_{\mathrm{y}}A_{\mathrm{s}} $$ 

 $$ N e_{i}\leqslant\frac{2}{3}\alpha_{1}f_{c}A r\frac{\sin^{3}\pi\alpha}{\pi}+f_{y}A_{s}r_{s}\frac{\sin\pi\alpha+\sin\pi\alpha_{t}}{\pi} $$ 

 $$ \alpha_{\mathrm{t}}=1.25-2\alpha $$ 

 $$ e_{i}=e_{0}+e_{a} $$ 

式中：A——圆形截面面积；

 $ A_{s} $  ——全部纵向普通钢筋的截面面积；

r——圆形截面的半径；

 $ r_{s} $  ——纵向普通钢筋重心所在圆周的半径；

 $ e_{0} $  ——轴向压力对截面重心的偏心距；

 $ e_{a} $  ——附加偏心距，按本规范第6.2.5条确定；

α——对应于受压区混凝土截面面积的圆心角（rad）与 $ 2\pi $ 的比值；

 $ \alpha_{t} $  ——纵向受拉普通钢筋截面面积与全部纵向普通钢筋截面面积的比值，当  $ \alpha $  大于 0.625 时，取  $ \alpha_{t} $  为 0。

注：本条适用于截面内纵向普通钢筋数量不少于6根的情况。

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl//6505bc93-8679-48a1-8b0a-c3e0c67d1bed/markdown_29/imgs/img_in_image_box_284_87_501_312.jpg?authorization=bce-auth-v1%2FALTAKzReLNvew3ySINYJ0fuAMN%2F2026-01-11T12%3A59%3A11Z%2F-1%2F%2Fc7226ad538f6df075be5abb8aa0bdc4b5bd3d672b387f951746908a9bc6765a9" alt="Image" width="27%" /></div>


<div style="text-align: center;">图 E.0.4 沿周边均匀配筋的圆形截面</div>


E.0.5 沿周边均匀配置纵向钢筋的环形和圆形截面偏心受拉构件，其正截面受拉承载力应符合本规范公式（6.2.25-1）的规定，式中的正截面受弯承载力设计值 $ M_{u} $ 可按本规范第E.0.2条的规定进行计算，但应取等号，并以 $ M_{u} $ 代替 $ Ne_{i} $ 。
