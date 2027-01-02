##############################################################################
#
#  PROJEKT:   Malen nach Zahlen 1.0.5 fuer FreeGEOS
#  DATEI:     local.mk  -  das Programm heisst "malnz" (mit der
#                          Fehlerpruef-Fassung "malnzec" 7 Zeichen)
#
##############################################################################

GEODE = malnz

# Wegen des Unterordners JpegErr sucht mkmf nicht von selbst nach .goc
OBJS  = JpegErr.obj malnz.obj
EOBJS := $(OBJS:S,.obj$,.eobj,g)

#include <$(SYSMAKEFILE)>
