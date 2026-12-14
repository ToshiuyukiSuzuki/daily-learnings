import urllib.request
import re

urls = [
    # 告示1452号 / jlira / mlit
    "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH3BEaxxZmV9FFZarlQ5qUvQpLCMYK2ivi4wp4xky_Jnw6vP8DUK-cUpCP8c31m3b-Naf0WrTjsaq6UajbiGuXr0O98If4ZEi0cX8kDhog9NDd0nvcotv31p8yKSA05wa4=",
    "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHhk2doloBm5KxLzQYWBesSIYO2AAgFrLZ2YwnefH3zj5S0xsTJailRU3o-YM_T-vMLwqETuWNe-tT6sRJ-0PRL3H5XQDfpC7af2yZ8bEnmELoBLyZMhuOq2jeiMKlTYzo=",
    "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEjySVBwvhXVHHHnScLTnZZPqWuOVtmTvY7AxcTcm7VdpKeUH_IAd_7EfMBVLl-_ZNoqVWcazFFYCGYInXGNEX7lWF2d7QxhuHfI92RbJZjnO_y2LkZL3iKPmsrZT_joFFkcoQD7NAtBcm5",
    "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGqwHVMO5SQjexIqMdBL4pPQGtuSkvbeKQO5Kqq9binRAGXZSnQCQKA4ecME2VFeS_FPMVxAICHAyE2NEiPJIKbg_dDS4Xs6eYDSCZYJooh8xvnjQLZTh8EJXa6CUKKtkZlk8ksBUgYapTq",
    # ffpri / hokkaido / wood-rescue
    "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFe0i7Wce8AYincGweVWcV2lTaGH_5SEj-dgvtxmgYsaaGpKf2Rleigqg0kr9t8nXucrZNlq-6-q3HUNzMW2K5XPnkXVusgpFN9uT6fZA==",
    "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFeYU5ZLWJcyzEV8aEqR-ncitxIdqZmpYpAIMM-KWZ7FEGOWaAjKvOGLdc4kcrbGQX0k6DuU7N9XBGAHYd1FKTv80KOG4UWbudNj_3tWr90Cmqie66wWz8KMMpVCBP3dT5EWSN3pXGZG7ftjKfj7Jxgye50aWUKDceV-fLUGjvt6Cu0D7IyrznzVleLHDqgc3NEFur5s0St5zwKkA2_-fg6OWb3xFyY65WHdsjuXgKiWfUdkaJJp4Vhy6G-fYnFErNasylkELHV75YcZo0jInC1t7FpETSJs6R7",
    "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE1MFT2NMyZXdUQ3NBaHIjIxOE3uHs3MX0Q-nrXkDHol4ygybuVGrBo2ooWbFzZUccCjxFuytYCs3617IBP2u7dyohbm3WVeZsELDd4ehtx_vMob6goKx8xk8d_KGlG8L4uldX22YTSveoYplM7krWX4bY9AXS9v1su_8tOapEb0VuqLvYDgSZcBvYLAWw_5rmsNK4RFOad3Iq5pV1V5pJWVpzw5MBgNuIHNgv3MBIVo5IvsYVuQ3bsm4Vb22Jvnr1oRaAK7pVwCPnfGgAVaSCjapAadAAFfSZg",
    "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF9zmpYGekmvzzN0STFkxBB9zSoT1K3I79Ys_KY3vUq-tgXh23xpB4shY5V6bYwsPDEA6hzr9ikw-cHHEx4BcEIi8i_IplyGdUhAphx1qdbkG1gC9d0WkDsXny5VZstArylqw==",
    "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHk-FiW63r2ITah1KXGOUJedDtXL8g_DCZQDrbv7hs--EU0wxDweHr4Mkc50xgECYrcF35rUUS9GXoy-AsJtDTExeX8lfn0XzHtk34Uf0ARpJSZzFuk3W_SeVf6_a6wPGMbJCw_opN21Sk=",
    "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEmHTrnz_QSSmPNVaHSTA-lSKjLUfZ-vErbET5sMUpqq_PouNIh6_ENyyiOkNQzwaH5RIzBvkdbRHBc-K1boqU-Rf58G1OuHIyWtAfFH6HyHbDRla6U9bZJL4K5AG-ERqz2Z0qlOKHSp5yZPmJ0nbZdSI6XP3PK5ORcefY=",
]

for u in urls:
    req = urllib.request.Request(u, headers={"User-Agent": "wood-guide-bot/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            print("OK:", r.status, r.geturl())
    except Exception as e:
        print("ERR:", u[:70], e)
