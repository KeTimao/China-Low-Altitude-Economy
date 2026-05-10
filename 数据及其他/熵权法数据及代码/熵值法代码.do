
xtset id year
//标准化
global pos_var  x1 x2 x3 x4 x5 x6 x7 x8 x9 x10 		
foreach i in $pos_var{
egen min_`i'=min(`i')
egen max_`i'=max(`i')
gen s`i'=(`i'-min_`i')/(max_`i'-min_`i') 
replace s`i'=0.0001 if s`i'==0
}
order ct id year dq did x* sx*
//计算指标比重p
forvalue i=1(1)10{		
egen sums_`i'=sum(sx`i')
gen p`i'=sx`i'/sums_`i'
}


//计算熵值e和信息效用值g
forvalue i=1(1)10{		
egen l`i'=sum(p`i'*ln(p`i'))
gen e`i'=-l`i'/ln(372)  	
gen g`i'=1-e`i'
}


//计算权重w
forvalue i=1(1)10{		
egen f`i'=rowtotal(g*)
gen w`i'=g`i'/f`i'
} 

//计算指标评价指数score和综合评价指数Score
forvalue i=1(1)10{		
gen score`i'=w`i'*sx`i' 
}
egen Score = rowtotal(sc*)

keep ct id dq did year score* Score

//输出宽面板数据
keep ct id dq did year  Score
reshape wide Score,i(id)j(year)





 


















