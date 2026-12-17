

## 附录 C 梁的整体稳定系数

C.0.1 等截面焊接工字形和轧制 H 型钢（图 C.0.1）简支梁的整体稳定系数  $ \varphi_{b} $  应按下列公式计算：

<div style="text-align: center;"><img src="imgs/附录C%20梁的整体稳定系数_page_0_img_0.jpg" alt="Image" width="18%" /></div>


<div style="text-align: center;"><img src="imgs/附录C%20梁的整体稳定系数_page_0_img_1.jpg" alt="Image" width="25%" /></div>


<div style="text-align: center;">（a）双轴对称焊接工字形截面（b）加强受压翼缘的单轴对称焊接工字形截面</div>


<div style="text-align: center;"><img src="imgs/附录C%20梁的整体稳定系数_page_0_img_2.jpg" alt="Image" width="20%" /></div>


<div style="text-align: center;"><img src="imgs/附录C%20梁的整体稳定系数_page_0_img_3.jpg" alt="Image" width="20%" /></div>


<div style="text-align: center;">(c) 加强受拉翼缘的单轴对称焊接工字形截面 (d) 轧制 H 型钢截面</div>


<div style="text-align: center;">图 C.0.1 焊接工字形和轧制 H 型钢</div>


 $$ \varphi_{\mathrm{b}}=\beta_{\mathrm{b}}\frac{4320}{\lambda_{\mathrm{y}}^{2}}\cdot\frac{A h}{W_{\mathrm{x}}}\left[\sqrt{1+\left(\frac{\lambda_{\mathrm{y}}t_{1}}{4.4h}\right)^{2}}+\eta_{\mathrm{b}}\right]\class{erratum}{\varepsilon_{\mathrm{k}}^{2}} \tag{C.0.1-1} $$

 $$ \lambda_{\mathrm{y}}=\frac{l_{\mathrm{1}}}{i_{\mathrm{y}}} \tag{C.0.1-2} $$

截面不对称影响系数  $ \eta_{b} $  应按下列公式计算：

对双轴对称截面（图 C.0.1（a）、（d））：

 $$ \eta_{\mathrm{b}}=0 \tag{C.0.1-3} $$

对单轴对称工字形截面（图 C.0.1（b）、（c））：

加强受压翼缘

 $$ \eta_{\mathrm{b}}=0.8\big(2\alpha_{\mathrm{b}}-1\big) \tag{C.0.1-4} $$

加强受拉翼缘

 $$ \eta_{\mathrm{b}}=2\alpha_{\mathrm{b}}-1 \tag{C.0.1-5} $$

 $$ \alpha_{\mathrm{b}}=\frac{I_{1}}{I_{1}+I_{2}} \tag{C.0.1-6} $$

当按公式（C.0.1-1）算得的 $ \varphi_{b} $ 值大于0.6时，应用下式计算的 $ \varphi_{b}^{\prime} $ 代替 $ \varphi_{b} $ 值：

 $$ \varphi_{\mathrm{b}}^{\prime} = 1.07-\frac{0.282}{\varphi_{\mathrm{b}}} \leq 1.0 \tag{C.0.1-7} $$

式中： $ \beta_{b} $  ——梁整体稳定的等效弯矩系数，应按表 C.0.1 采用；

 $ \lambda_{y} $  ——梁在侧向支承点间对截面弱轴 y-y 的长细比；

A——梁的毛截面面积；

h、 $ t_{1} $ ——梁截面的全高和受压翼缘厚度，等截面铆接（或高强度螺栓连接）简支梁，其受压翼缘厚度 $ t_{1} $ 包括翼缘角钢厚度在内；

 $ l_{1} $ ——梁受压翼缘侧向支承点之间的距离；

 $ i_{y} $  ——梁毛截面对 y 轴的回转半径；

 $ I_{1} $ 、 $ I_{2} $ ——分别为受压翼缘和受拉翼缘对 y 轴的惯性矩。

<div style="text-align: center;">表 C.0.1 H 型钢和等截面工字形简支梁的系数  $ \beta_{b} $ </div>



<table border=1 style='margin: auto; width: max-content;'><tr><td style='text-align: center;'>项次</td><td style='text-align: center;'>侧向支承</td><td colspan="2">荷载</td><td style='text-align: center;'>\(\xi \leq 2.0\)</td><td style='text-align: center;'>\(\xi \gt 2.0\)</td><td style='text-align: center;'>适用范围</td></tr><tr><td style='text-align: center;'>1</td><td rowspan="4">跨中无侧向支承</td><td rowspan="2">均布荷载作用在</td><td style='text-align: center;'>上翼缘</td><td style='text-align: center;'>\(0.69+0.13\xi\)</td><td style='text-align: center;'>0.95</td><td rowspan="4">图C.0.1(a)、(b)和(d)的截面</td></tr><tr><td style='text-align: center;'>2</td><td style='text-align: center;'>下翼缘</td><td style='text-align: center;'>\(1.73-0.20\xi\)</td><td style='text-align: center;'>1.33</td></tr><tr><td style='text-align: center;'>3</td><td rowspan="2">集中荷载作用在</td><td style='text-align: center;'>上翼缘</td><td style='text-align: center;'>\(0.73+0.18\xi\)</td><td style='text-align: center;'>1.09</td></tr><tr><td style='text-align: center;'>4</td><td style='text-align: center;'>下翼缘</td><td style='text-align: center;'>\(2.23-0.28\xi\)</td><td style='text-align: center;'>1.67</td></tr><tr><td style='text-align: center;'>5</td><td rowspan="3">跨度中点有一个侧向支承点</td><td rowspan="2">均布荷载作用在</td><td style='text-align: center;'>上翼缘</td><td colspan="2">1.15</td><td rowspan="6">图C.0.1中的所有截面</td></tr><tr><td style='text-align: center;'>6</td><td style='text-align: center;'>下翼缘</td><td colspan="2">1.40</td></tr><tr><td style='text-align: center;'>7</td><td colspan="2">集中荷载作用在截面高度的任意位置</td><td colspan="2">1.75</td></tr><tr><td style='text-align: center;'>8</td><td rowspan="2">跨中有不少于两个等距离侧向支承点</td><td rowspan="2">任意荷载作用在</td><td style='text-align: center;'>上翼缘</td><td colspan="2">1.20</td></tr><tr><td style='text-align: center;'>9</td><td style='text-align: center;'>下翼缘</td><td colspan="2">1.40</td></tr><tr><td style='text-align: center;'>10</td><td colspan="3">梁端有弯矩,但跨中无荷载作用</td><td colspan="2">\(1.75-1.05(M_{2}/M_{1})+0.3(M_{2}/M_{1})^{2}\)但\(\leq 2.3\)</td></tr></table>

注：1  $ \xi $  为参数， $ \xi=\frac{l_{1}t_{1}}{b_{1}h} $ ，其中 $ b_{1} $ 为受压翼缘的宽度。

2  $ M_{1} $  和  $ M_{2} $  为梁的端弯矩，使梁产生同向曲率时  $ M_{1} $  和  $ M_{2} $  取同号，产生反向曲率时取异号， $ \left|M_{1}\right|\geq\left|M_{2}\right| $ 。

3 表中项次 3、4 和 7 的集中荷载是指一个或少数几个集中荷载位于跨中央附近的情况，对其他情况的集中荷载，应按表中项次 1、2、5、6 内的数值采用。

4 表中项次 8、9 的  $ \beta_{b} $ ，当集中荷载作用在侧向支承点处时，取  $ \beta_{b}=1.20 $ 。

5 荷载作用在上翼缘系指荷载作用点在翼缘表面，方向指向截面形心；荷载作用在下翼缘系指荷载作用点在翼缘表面，方向背向截面形心。

6 对  $ \alpha_{b}>0.8 $  的加强受压翼缘工字形截面，下列情况的  $ \beta_{b} $  值应乘以相应的系数：

项次1：当 $ \xi\leq1.0 $ 时，乘以0.95；

项次3：当 $ \xi\leq0.5 $ 时，乘以0.90；当 $ 0.5<\xi\leq1.0 $ 时，乘以0.95。

C.0.2 轧制普通工字形简支梁的整体稳定系数  $ \varphi_{b} $  应按表 C.0.2 采用，当所得的  $ \varphi_{b} $  值大于 0.6 时，应按本标准式（C.0.1-7）算得的代替值。

<div style="text-align: center;">表 C.0.2 轧制普通工字钢简支梁的  $ \varphi_{b} $ </div>



<table border=1 style='margin: auto; width: max-content;'><tr><td rowspan="2">项次</td><td rowspan="2" colspan="3">荷载情况</td><td rowspan="2">工字钢型号</td><td colspan="9">自由长度\(l_{1}\)<span class="erratum" title="勘误 · 按钢标勘误表校正">（m）</span></td></tr><tr><td style='text-align: center;'>2</td><td style='text-align: center;'>3</td><td style='text-align: center;'>4</td><td style='text-align: center;'>5</td><td style='text-align: center;'>6</td><td style='text-align: center;'>7</td><td style='text-align: center;'>8</td><td style='text-align: center;'>9</td><td style='text-align: center;'>10</td></tr><tr><td rowspan="3">1</td><td rowspan="12">跨中无侧向支承点的梁</td><td rowspan="6">集中荷载作用于</td><td rowspan="3">上翼缘</td><td style='text-align: center;'>10~20</td><td style='text-align: center;'>2.00</td><td style='text-align: center;'>1.30</td><td style='text-align: center;'>0.99</td><td style='text-align: center;'>0.80</td><td style='text-align: center;'>0.68</td><td style='text-align: center;'>0.58</td><td style='text-align: center;'>0.53</td><td style='text-align: center;'>0.48</td><td style='text-align: center;'>0.43</td></tr><tr><td style='text-align: center;'>22~32</td><td style='text-align: center;'>2.40</td><td style='text-align: center;'>1.48</td><td style='text-align: center;'>1.09</td><td style='text-align: center;'>0.86</td><td style='text-align: center;'>0.72</td><td style='text-align: center;'>0.62</td><td style='text-align: center;'>0.54</td><td style='text-align: center;'>0.49</td><td style='text-align: center;'>0.45</td></tr><tr><td style='text-align: center;'>36~63</td><td style='text-align: center;'>2.80</td><td style='text-align: center;'>1.60</td><td style='text-align: center;'>1.07</td><td style='text-align: center;'>0.83</td><td style='text-align: center;'>0.68</td><td style='text-align: center;'>0.56</td><td style='text-align: center;'>0.50</td><td style='text-align: center;'>0.45</td><td style='text-align: center;'>0.40</td></tr><tr><td rowspan="3">2</td><td rowspan="3">下翼缘</td><td style='text-align: center;'>10~20</td><td style='text-align: center;'>3.10</td><td style='text-align: center;'>1.95</td><td style='text-align: center;'>1.34</td><td style='text-align: center;'>1.01</td><td style='text-align: center;'>0.82</td><td style='text-align: center;'>0.69</td><td style='text-align: center;'>0.63</td><td style='text-align: center;'>0.57</td><td style='text-align: center;'>0.52</td></tr><tr><td style='text-align: center;'>22~40</td><td style='text-align: center;'>5.50</td><td style='text-align: center;'>2.80</td><td style='text-align: center;'>1.84</td><td style='text-align: center;'>1.37</td><td style='text-align: center;'>1.07</td><td style='text-align: center;'>0.86</td><td style='text-align: center;'>0.73</td><td style='text-align: center;'>0.64</td><td style='text-align: center;'>0.56</td></tr><tr><td style='text-align: center;'>45~63</td><td style='text-align: center;'>7.30</td><td style='text-align: center;'>3.60</td><td style='text-align: center;'>2.30</td><td style='text-align: center;'>1.62</td><td style='text-align: center;'>1.20</td><td style='text-align: center;'>0.96</td><td style='text-align: center;'>0.80</td><td style='text-align: center;'>0.69</td><td style='text-align: center;'>0.60</td></tr><tr><td rowspan="3">3</td><td rowspan="6">均布荷载作用于</td><td rowspan="3">上翼缘</td><td style='text-align: center;'>10~20</td><td style='text-align: center;'>1.70</td><td style='text-align: center;'>1.12</td><td style='text-align: center;'>0.84</td><td style='text-align: center;'>0.68</td><td style='text-align: center;'>0.57</td><td style='text-align: center;'>0.50</td><td style='text-align: center;'>0.45</td><td style='text-align: center;'>0.41</td><td style='text-align: center;'>0.37</td></tr><tr><td style='text-align: center;'>22~40</td><td style='text-align: center;'>2.10</td><td style='text-align: center;'>1.30</td><td style='text-align: center;'>0.93</td><td style='text-align: center;'>0.73</td><td style='text-align: center;'>0.60</td><td style='text-align: center;'>0.51</td><td style='text-align: center;'>0.45</td><td style='text-align: center;'>0.40</td><td style='text-align: center;'>0.36</td></tr><tr><td style='text-align: center;'>45~63</td><td style='text-align: center;'>2.60</td><td style='text-align: center;'>1.45</td><td style='text-align: center;'>0.97</td><td style='text-align: center;'>0.73</td><td style='text-align: center;'>0.59</td><td style='text-align: center;'>0.50</td><td style='text-align: center;'>0.44</td><td style='text-align: center;'>0.38</td><td style='text-align: center;'>0.35</td></tr><tr><td rowspan="3">4</td><td rowspan="3">下翼缘</td><td style='text-align: center;'>10~20</td><td style='text-align: center;'>2.50</td><td style='text-align: center;'>1.55</td><td style='text-align: center;'>1.08</td><td style='text-align: center;'>0.83</td><td style='text-align: center;'>0.68</td><td style='text-align: center;'>0.56</td><td style='text-align: center;'>0.52</td><td style='text-align: center;'>0.47</td><td style='text-align: center;'>0.42</td></tr><tr><td style='text-align: center;'>22~40</td><td style='text-align: center;'>4.00</td><td style='text-align: center;'>2.20</td><td style='text-align: center;'>1.45</td><td style='text-align: center;'>1.10</td><td style='text-align: center;'>0.85</td><td style='text-align: center;'>0.70</td><td style='text-align: center;'>0.60</td><td style='text-align: center;'>0.52</td><td style='text-align: center;'>0.46</td></tr><tr><td style='text-align: center;'>45~63</td><td style='text-align: center;'>5.60</td><td style='text-align: center;'>2.80</td><td style='text-align: center;'>1.80</td><td style='text-align: center;'>1.25</td><td style='text-align: center;'>0.95</td><td style='text-align: center;'>0.78</td><td style='text-align: center;'>0.65</td><td style='text-align: center;'>0.55</td><td style='text-align: center;'>0.49</td></tr><tr><td rowspan="3">5</td><td rowspan="3" colspan="3">跨中有侧向支承点的梁（不论荷载作用点在截面高度上的位置）</td><td style='text-align: center;'>10~20</td><td style='text-align: center;'>2.20</td><td style='text-align: center;'>1.39</td><td style='text-align: center;'>1.01</td><td style='text-align: center;'>0.79</td><td style='text-align: center;'>-0.66</td><td style='text-align: center;'>0.57</td><td style='text-align: center;'>0.52</td><td style='text-align: center;'>0.47</td><td style='text-align: center;'>0.42</td></tr><tr><td style='text-align: center;'>22~40</td><td style='text-align: center;'>3.00</td><td style='text-align: center;'>1.80</td><td style='text-align: center;'>1.24</td><td style='text-align: center;'>0.96</td><td style='text-align: center;'>0.76</td><td style='text-align: center;'>0.65</td><td style='text-align: center;'>0.56</td><td style='text-align: center;'>0.49</td><td style='text-align: center;'>0.43</td></tr><tr><td style='text-align: center;'>45~63</td><td style='text-align: center;'>4.00</td><td style='text-align: center;'>2.20</td><td style='text-align: center;'>1.38</td><td style='text-align: center;'>1.01</td><td style='text-align: center;'>0.80</td><td style='text-align: center;'>0.66</td><td style='text-align: center;'>0.56</td><td style='text-align: center;'>0.49</td><td style='text-align: center;'>0.43</td></tr></table>

注：1 同表 C.0.1 的注 3、5。

2 表中的  $ \varphi_{b} $  适用于 Q235 钢。对其他钢号，表中数值应乘以  $ \varepsilon_{k} $  。

C.0.3 轧制槽钢简支梁的整体稳定系数，不论荷载的形式和荷载作用点在截面高度上的位置，均可按下式计算：

 $$ \varphi_{\mathrm{b}}=\frac{570b t}{l_{1}h}\cdot\varepsilon_{\mathrm{k}}^{2} \tag{C.0.3} $$

式中：h、b、t——分别为槽钢截面的高度、翼缘宽度和平均厚度。

当按公式（C.0.3）算得的  $ \varphi_{b} $  值大于 0.6 时，应按本标准式（C.0.1-7）算得相应的  $ \varphi_{b}^{\prime} $  代替  $ \varphi_{b} $  值。

C.0.4 双轴对称工字形等截面悬臂梁的整体稳定系数，可按本标准式（C.0.1-1）计算，但式中系数  $ \beta_{b} $  应按表 C.0.4 查得，当按本标准式（C.0.1-2）计算长细比  $ \lambda_{y} $  时， $ l_{1} $  为悬臂梁的悬伸长度。当求得的  $ \varphi_{b} $  值大于 0.6 时，应按本标准式（C.0.1-7）算得的  $ \varphi_{b}^{\prime} $  代替  $ \varphi_{b} $  值。

<div style="text-align: center;">表 C.0.4 双轴对称工字形等截面悬臂梁的系数  $ \beta_{b} $ </div>



<table border=1 style='margin: auto; width: max-content;'><tr><td style='text-align: center;'>项次</td><td colspan="2">荷载形式</td><td style='text-align: center;'>\(0.60\leq \xi \leq 1.24\)</td><td style='text-align: center;'>\(1.24\lt \xi \leq 1.96\)</td><td style='text-align: center;'>\(1.96\lt \xi \leq 3.10\)</td></tr><tr><td style='text-align: center;'>1</td><td rowspan="2">自由端一个集中荷载作用在</td><td style='text-align: center;'>上翼缘</td><td style='text-align: center;'>\(0.21+0.67\xi\)</td><td style='text-align: center;'>\(0.72+0.26\xi\)</td><td style='text-align: center;'>\(1.17+0.03\xi\)</td></tr><tr><td style='text-align: center;'>2</td><td style='text-align: center;'>下翼缘</td><td style='text-align: center;'>\(2.94-0.65\xi\)</td><td style='text-align: center;'>\(2.64-0.40\xi\)</td><td style='text-align: center;'>\(2.15-0.15\xi\)</td></tr><tr><td style='text-align: center;'>3</td><td colspan="2">均布荷载作用在上翼缘</td><td style='text-align: center;'>\(0.62+0.82\xi\)</td><td style='text-align: center;'>\(1.25+0.31\xi\)</td><td style='text-align: center;'>\(1.66+0.10\xi\)</td></tr></table>

注：1 本表是按支承端为固定的情况确定的，当用于由邻跨延伸出来的伸臂梁时，应在构造上采取措施加强支承处的抗扭能力。

2 表中  $ \xi $  见表 C.0.1 注 1。

C.0.5 均匀弯曲的受弯构件，当  $ \lambda_{y} \leq 120\varepsilon_{k} $  时，其整体稳定系数  $ \varphi_{b} $  可按下列近似公式计算：

1 工字形截面：

双轴对称

 $$ \varphi_{\mathrm{b}}=1.07-\frac{\lambda_{\mathrm{y}}^{2}}{44000\varepsilon_{\mathrm{k}}^{2}} \tag{C.0.5-1} $$

单轴对称

 $$ \varphi_{\mathrm{b}}=1.07-\frac{W_{\mathrm{x}}}{\left(2\alpha_{\mathrm{b}}+0.1\right)A h}\cdot\frac{\lambda_{\mathrm{y}}^{2}}{14000\varepsilon_{\mathrm{k}}^{2}} \tag{C.0.5-2} $$

2 弯矩作用在对称轴平面，绕 x 轴的 T 形截面：

1) 弯矩使翼缘受压时：

双角钢 T 形截面

 $$ \varphi_{\mathrm{b}}=1-0.0017\lambda_{\mathrm{y}}/\varepsilon_{\mathrm{k}} \tag{C.0.5-3} $$

剖分 T 型钢和两板组合 T 形截面

 $$ \varphi_{\mathrm{b}}=1-0.0022\lambda_{\mathrm{y}}/\varepsilon_{\mathrm{k}} \tag{C.0.5-4} $$

2) 弯矩使翼缘受拉且腹板宽厚比不大于  $ 18 \varepsilon_{k} $  时：

 $$ \varphi_{\mathrm{b}}=1-0.0005\lambda_{\mathrm{y}}/\varepsilon_{\mathrm{k}} \tag{C.0.5-5} $$

当按公式（C.0.5-1）和公式（C.0.5-2）算得的 $ \varphi_{b} $ 值大于1.0时，取 $ \varphi_{b}=1.0 $ 。