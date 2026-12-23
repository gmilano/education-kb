# UNA sola implementacion, usada por la puerta Y por sus controles.
# Un control que ejerce OTRO codigo que la puerta no controla nada (defecto del p1148, dicho).
# Regla: dentro de un bloque de tabla, en cuanto aparece un SEPARADOR todo lo que sigue es CUERPO
# (= DATO), pase lo que pase con su texto. Solo puede ser cabecera una fila ANTES del separador.
# Una cabecera legitima va SEGUIDA de separador; una con forma de cabecera y SIN separador detras,
# y que no esta en el cuerpo, es una CABECERA HUERFANA viviendo como dato.
function is_sep(l){ return (l ~ /^\|[ :|-]+\|?$/) }
function hdrshape(l,   n,i,c,cells,a){
  n=split(l,a,"|"); cells=""
  for(i=2;i<n;i++){ c=a[i]; gsub(/^[ \t*`]+|[ \t*`]+$/,"",c); cells=cells "\x1f" tolower(c) }
  # forma de cabecera = TODAS sus celdas son nombres de columna de este KB
  n=split(cells,a,"\x1f"); if(n<3) return 0
  for(i=2;i<=n;i++){
    if(a[i] !~ /^(nombre|name|repo|repositorio|licencia|license|descripcion|description|estrellas|stars|region|región|notas|notes|fuente|source|qué aportó esta pierna|densidad)$/) return 0
  }
  return 1
}
{ L[NR]=$0 }
END{
  inbody=0; flagged=0
  for(i=1;i<=NR;i++){
    if(L[i] !~ /^\|/){ inbody=0; continue }          # fin del bloque de tabla
    if(is_sep(L[i])){ inbody=1; continue }            # separador => a partir de aqui, CUERPO
    if(inbody) continue                              # en el cuerpo NADA es cabecera
    if(hdrshape(L[i]) && !is_sep(L[i+1])){ flagged++; printf "    linea %d: %s\n", i, substr(L[i],1,72) }
  }
  print flagged > "/dev/stdout"
}
