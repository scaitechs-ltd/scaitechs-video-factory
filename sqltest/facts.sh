g(){ curl -sL --compressed -m 40 -A 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/141.0 Safari/537.36' "$1" | sed 's/<[^>]*>/ /g' | tr -s ' \n\r\t' ' ' > /tmp/t; shift; for p in "$@"; do echo "FACT [$p] $(grep -oiP ".{0,130}$p.{0,170}" /tmp/t | head -${N:-3})"; done; }
g https://www.legislation.gov.uk/uksi/2002/2665/note '10 years' 'underground cables'
g https://www.legislation.gov.uk/uksi/2002/2665/regulation/5 'years'
g https://www.legislation.gov.uk/uksi/2002/2665/regulation/15 'map'
g https://www.ecfr.gov/current/title-49/subtitle-B/chapter-III/subchapter-B/part-396/section-396.3 '30 consecutive' 'six months' '6 months'
N=12 g https://www.ibm.com/support/pages/node/234803 'plus[a-z]\b'
g https://www.legislation.gov.uk/uksi/2015/398/regulation/1 'come into force'
g https://www.ibm.com/products/db2-bridge 'schema' 'price|pricing|cost' 
g https://community.ibm.com/community/user/blogs/divya-ramchandani/2026/11/04/schema-conversion-made-simple-converting-oracle-and-teradata-ddls-to-db2-using-ibm-db2-bridge 'grammar' 'paste|upload' 'editor' 'trigger' 'package'
