# mvm.sh "plan:liste ..." : planches de mouvement (2 à la fois)
for x in $1; do echo "${x%:*} ${x#*:}"; done | SC=mimi_nature EC=.3 xargs -P 3 -L1 bash -c 'bash mouv1.sh $0 $1'
