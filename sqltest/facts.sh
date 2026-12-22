curl -sL --compressed -A 'Mozilla/5.0 Chrome/141.0' https://www.ibm.com/support/pages/node/234803 | sed 's/<[^>]*>/ /g' | grep -iE 'plus|psdi|prefix' | cut -c1-300 | head -40 | sed 's/^/PRE /'
