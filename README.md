# Campus Network Devices API

Universitet kampusundakı şəbəkə avadanlıqlarının (kamera, access point, switch) yerləşdiyi yeri, IP ünvanını, aktivlik statusunu və son yoxlanış tarixini izləmək üçün **FastAPI** və **raw SQLite** ilə hazırlanmış REST API.

## Problemin təsviri
Fərqli bina və mərtəbələrdəki şəbəkə qurğularının əl ilə izlənməsi inventar xətalarına və məlumatların köhnəlməsinə səbəb olur. Bu API strukturlaşdırılmış validasiya, token autentifikasiyası və SQLite verilənlər bazası ilə cihaz qeydiyyatını mərkəzləşdirir.

## Verilənlər modeli (`DeviceCreate` / `DeviceResponse`)
- `id` (`int`): Verilənlər bazası tərəfindən avtomatik yaradılır (`PRIMARY KEY AUTOINCREMENT`). Client göndərmir.
- `device_name` (`str`): Qurğunun adı (`min_length=3, max_length=50`).
- `device_type` (`Literal["camera", "access_point", "switch"]`): Qurğunun tipi.
- `building_floor` (`int`): Yerləşdiyi mərtəbə (`ge=-1, le=5`).
- `location` (`str`): Dəqiq yerləşmə (`min_length=2, max_length=100`).
- `ip_address` (`str`): Düzgün IPv4 formatı (`ipaddress.IPv4Address` yoxlanışı).
- `is_online` (`bool`): Qurğunun hazırkı aktivlik statusu.
- `last_checked` (`date`): Son yoxlanış tarixi (gələcək tarix ola bilməz).

## Quraşdırma və işə salma
    python3 -m venv venv
    source venv/bin/activate
    pip install fastapi uvicorn
    uvicorn main:app --reload

Swagger UI: `http://127.0.0.1:8000/docs`

## Autentifikasiya
Bütün endpoint-lər `X-Token` header tələb edir. Default token: `campus-secret-token` (`API_TOKEN` mühit dəyişəni ilə dəyişdirilə bilər).

## Endpoint-lər
- `POST /devices/` — Yeni qurğu əlavə edir (`201 Created`)
- `GET /devices/` — Bütün qurğuları siyahılayır (`200 OK`)
- `GET /devices/{device_id}` — ID-yə görə qurğu gətirir (`200 OK` / `404 Not Found`)
- `DELETE /devices/{device_id}` — ID-yə görə qurğu silir (`204 No Content` / `404 Not Found`)

## AI alətlərindən istifadə bəyannaməsi
Bu layihənin strukturunun qurulması, Pydantic validasiya qaydalarının yazılması və sənədləşmənin hazırlanması zamanı **Google Gemini** süni intellekt asistentindən istifadə olunub. Bütün kodlar yoxlanılıb, lokal mühitdə işə salınıb və Swagger UI üzərindən test edilib.
