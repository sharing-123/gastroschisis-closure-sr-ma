suppressMessages(library(meta))
S<-readRDS("analysis/models.rds")
for(k in c("SEPSIS","DEATH","HERNIA")){m<-S$MODELS[[paste(k,"DC_vs_FC primary")]]$m; cat(k,m$k,sum(m$n.e+m$n.c),round(exp(c(m$TE.random,m$lower.random,m$upper.random)),3),"I2",round(100*m$I2,1),"p",round(m$pval.random,3),"\n")}
x<-S$MODELS[["DEATH DC_vs_FC primary"]]$m
run<-function(e,c,lab){ee<-x$event.e;cc<-x$event.c;i<-grep("Singh",x$studlab);ee[i]<-e;cc[i]<-c;m<-metabin(ee,x$n.e,cc,x$n.c,studlab=x$studlab,sm="RR",method="Inverse",method.random.ci="HK",method.tau="REML",incr=0.5,common=FALSE);cat(lab,m$k,round(exp(c(m$TE.random,m$lower.random,m$upper.random)),3),"\n")}
run(3,4,"primary_check"); run(1,7,"table3"); run(4,4,"all_deaths")
y<-update(x,subset=!grepl("Singh",x$studlab)); cat("without_Singh",y$k,round(exp(c(y$TE.random,y$lower.random,y$upper.random)),3),"\n")
