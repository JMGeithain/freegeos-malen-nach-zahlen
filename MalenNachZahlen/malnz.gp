##############################################################################
#
#  PROJEKT:   Malen nach Zahlen 1.0.4 fuer FreeGEOS
#  DATEI:     malnz.gp  -  Geode-Parameter fuer den GLUE-Linker
#
##############################################################################

name     malnz.app
longname "Malen nach Zahlen"

# Kennung MALZ mit eigener Hersteller-ID 16506 (Programm und Icon)
tokenchars "MALZ"
tokenid    16506

type   appl, process, single
class  MProcessClass
appobj MApp

heapspace 20000
# JPEG-Bilder entschluesseln braucht mehr Stapel als ueblich
stack     8000

library geos
library ui
library ansic
library spool
library ijgjpeg

# Fehlerausgang der JPEG-Bibliothek: muss fest im Speicher liegen
resource ASM_FIXED    code read-only shared fixed
resource AppResource  ui-object
resource Interface    ui-object
resource DialogUI     ui-object
resource PrintUI      ui-object
# Anzeige und Rechnen laufen im Prozess, nicht im UI-Thread: Menues und
# Mauszeiger bleiben so auch waehrend der Berechnung beweglich.
resource Content      object
resource ICONRESOURCE ui-object
resource StringsUI    lmem read-only shared
resource PhotoCode    code read-only shared
resource CalcCode     code read-only shared
resource LineCode     code read-only shared
resource PageCode     code read-only shared
resource PrintCode    code read-only shared
resource LogicCode    code read-only shared
resource FilterCode   code read-only shared

export MContentClass
export MPanelClass
export MFileSelClass
