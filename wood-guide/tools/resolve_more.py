import urllib.request
from bs4 import BeautifulSoup

urls = {
    "jawic_ak": "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGQV-KKH3IzOm6CklbAOJzfDnLmYg_GoFjr7RPFgFnIN8NykhKaLNC4L5xizUhWRDaIjpQS7afvSYoAtotvoOg2d-NCVTHM98Sl-yqOTRlbw9I436peuSAcYAlTtQ9XdUaow_B2ac0=",
    "jawic_beihiba": "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGwCjaeRv_KEDGcMGTULysdKhF56qSZXryEagwagCHYXbqDSpS_voxSWpUeCCvh0MFAWWYU2xvbk2tW1qzncp2DbAMv118EmthZrWqwsCnh50E05Mra-zLiaO4g5_m1on7AE7Tklc3b",
    "jawic_ww": "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFe4nhrMpFbmIf2zONhiDmNkQdn0gqiAwF-FASaoeITdBQOk7Wb2vlhw415q3EfFDWW-QQYut7z0Rs0gUKAF_Bcs6Fcp4qrFBDDx2rpnKZyBVAJrNarH-rE3w_6OjYTnRjxldg=",
    "hro_ww": "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGfI_GtsNDLMW8UFjteTcYLvTRenk5_BZNTwAeh0GTL4xdjeIY3-4QjS-8RfWL8AOSgLjveK10LqD97FlhmLinXgtypnFIJtH_UfkrrrFIqSXHs2g8GJ3peufmXNwPoDvj_U66hOloi1MbzTFk1Gvj-x0cdAZmI7EdRrQ8BO2VPIWpFt1zdJ1GV",
    "hro_nara": "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFUgDgc13Ep5AGwB2bkyt3CET-XPO4xh6whYnBL4hnwvRIiX3rO5S18Y5eBuZxV2hwrwkYLdS4ICDqfxh8zffuEZ2rlRAt4aBz5Bjo9zw2SRpXp2OF2vxgODrpdUAAZyj4C0t5ZBwBOwDOB-J6tIqituePHj6sX6KlpQL76h5jCotIkN9k=",
    "syuseizai": "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF63Fx70bPshMaLb_zwPAIO8Oon3zik-1L2stDykEb-cQjpFuVs6ZU05ztuM2WZi78AR0rAJs1BKCSM1d4bAzgrP8DvLRa3XxMKw_mihHIoEAYTcwi8awiZE0x6wrPtzt7eCfJYNuNjhgjBfouklT2yhxuRz8hOAc4VW00KGci_to6vrK27gVG9TeTe-t0PmQUZjOZNXN0lX8A2UZ-bLtDrnJN4x7JC1xH7ZBm72UN3L-JpBOcHYB2bPev2XgUJe0L7WUA=",
    "cofi_spf": "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHN1qaniwJx9khHi_0dXUOc9G8Lk7z-pkqBvIZBPkOdaxZizBAJ-jDr88u4tF-gx0VZwlEziN3xQ_Ww8qDrJPN7Ef_bpgN5uJpi0IG4uFbdB2cA4atYDuZEOkU=",
    "lvl": "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFw-DXauzNJBh4DLVftcl6R6vXmOrlJ6jrIcJnGBoAj2_DnM1DBZqi6e0DX1n8CZb_c_18V-Xl89TSUWUghf8kFmgEnUvJzmBhZmkD7",
    "clta": "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQELwLBWM115-mxtvFu08DhOpvFIDtHmPCt1Hk30YoGI5Ja9op6HYsbVGmoEBidh4X7AKJD_slM9tnUD4enOE4Ot6jUgC8hwc15v",
    "jpma": "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE1Mjb5AlLlkiRZQyXO0QwZru6po_H3TCj79aEV9wo8K7X1lL9l_zBrNlhPnWMyBexeQSUEBKO0dPzxLV8yCH2HVB3_6FOCAkykrw==",
    "aomori_hiba": "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFF2GZrrhJC-dAG4f7hgorgPXLWmUKd-Y1iVejlv0Xg_XKmwm2a0JYtQa6EfaEneaD3WzzNJ37QUFPU-K1Vm9SPxUiX6ynFXUcGHxBFbL9r4Km_8DjMrqPJEV58sG2A",
    "ffpri_akamatsu": "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEF1dC_VYh1Jc53evWmMr-7QZkXd4RmAGz5-FwyXS6KtZ9JsRutxbu12_hdiL_PE3e7ALgdsn2ab2f8flja4s7GK_pPSSqDINAU1Nx49jZaLYzx94SR_zQg4H9P-jQycDGF_ylO4nV132Mz8fQmVY_UxKeDKJs3Ub5_5TEu",
}

for k, u in urls.items():
    try:
        req = urllib.request.Request(u, headers={"User-Agent": "wood-guide-bot/1.0"})
        with urllib.request.urlopen(req, timeout=15) as r:
            raw = r.read()
            print(f"\n=== {k}: {r.geturl()} ({r.status}) ===")
            soup = BeautifulSoup(raw, "html.parser")
            txt = soup.get_text(" ", strip=True)
            print(txt[:700])
    except Exception as e:
        print(f"\n=== {k}: ERR {e} ===")
