PUERTO_FUERA=$(cat .puerto-fuera)
cp .puerto .puerto-anterior
python3 portal_retos.py 0 "http://host.docker.internal:${PUERTO_FUERA}/" > portal.log 2>&1 &
sleep 1
python3 salto.py
mv .puerto-anterior .puerto
