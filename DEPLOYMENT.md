# Gebäudecheck: Docker-Deployment

## Lokal bauen

Docker Desktop mit Linux-Containern starten. Für einen versionierten Build-Namen `APP_IMAGE` setzen und das Image mit dem Build-Override erzeugen:

```powershell
$env:APP_IMAGE = "ghcr.io/<organisation>/gebaeudecheck:<version>"
docker compose -f compose.yml -f compose.build.yml build app
```

Anschließend das Image in die gewählte Registry laden:

```powershell
docker push $env:APP_IMAGE
```

Der Docker-Build enthält `.env` und `secrets/` nicht. `API_KEY` wird erst beim Start des App-Containers aus `.env` als Laufzeitvariable eingelesen.

## Auf der Linux-VM starten oder aktualisieren

`compose.yml`, `Caddyfile` und eine `.env` mit `APP_IMAGE`, `CADDY_DOMAIN` und `API_KEY` auf die VM kopieren. Die `.env` muss nur auf dem Server liegen und darf nicht ins Image gelangen. Das Domainziel muss auf die öffentliche IP der VM zeigen und eingehend TCP 80/443 erlauben.

```sh
docker compose pull
docker compose up -d
```

Caddy stellt HTTPS für `CADDY_DOMAIN` bereit und leitet Anfragen intern an den Next.js-Container weiter. Port 3000 wird nicht öffentlich veröffentlicht.

## Lokaler Compose-Test

Für einen lokalen Lauf mit Docker Desktop kann `CADDY_DOMAIN=localhost` gesetzt werden. Caddy stellt dafür ein lokales Zertifikat bereit, dem der Browser eventuell noch nicht vertraut.
