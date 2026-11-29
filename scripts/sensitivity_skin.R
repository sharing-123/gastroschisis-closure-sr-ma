## Sutureless against fascial closure with the DeUgarte 2020 skin closure comparison added
suppressMessages(library(meta))
S <- readRDS("analysis/models.rds")
suppressMessages(library(estmeansd))
d <- read.csv("data/arms_skin.csv", fileEncoding = "UTF-8-BOM")
set.seed(20261123)
for (p in c("e", "c")) for (i in seq_len(nrow(d))) {
  r <- bc.mean.sd(min.val = d[[paste0(p, "_mn")]][i], med.val = d[[paste0(p, "_med")]][i], max.val = d[[paste0(p, "_mx")]][i], n = d[[paste0(p, "_n")]][i])
  d[i, paste0(p, "_M")] <- r$est.mean; d[i, paste0(p, "_S")] <- r$est.sd
}
for (o in c("LOS", "VD", "FF")) {
  m <- S$MODELS[[paste(o, "SL_vs_FC primary")]]$m
  new <- d[d$contrast == "SKIN_vs_FASC" & d$outcome == o, ]
  stopifnot(nrow(new) == 1)
  fit <- function(en, em, es, cn, cm, cs) metacont(en, em, es, cn, cm, cs, sm = "MD", method.tau = "REML", method.random.ci = "HK", common = FALSE)
  base <- fit(m$n.e, m$mean.e, m$sd.e, m$n.c, m$mean.c, m$sd.c)
  both <- fit(c(m$n.e, new$e_n), c(m$mean.e, new$e_M), c(m$sd.e, new$e_S), c(m$n.c, new$c_n), c(m$mean.c, new$c_M), c(m$sd.c, new$c_S))
  stopifnot(abs(base$TE.random - m$TE.random) < 1e-6)
  cat(sprintf("%s primary %.1f (%.1f to %.1f) k=%d | with skin closure report %.1f (%.1f to %.1f) k=%d\n", o,
      base$TE.random, base$lower.random, base$upper.random, base$k, both$TE.random, both$lower.random, both$upper.random, both$k))
}
