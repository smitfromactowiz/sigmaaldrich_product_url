import requests
from lxml import html
import json

# headers = {
#     'Upgrade-Insecure-Requests': '1',
#     'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36',
#     'sec-ch-ua': '"Google Chrome";v="147", "Not.A/Brand";v="8", "Chromium";v="147"',
#     'sec-ch-ua-mobile': '?0',
#     'sec-ch-ua-platform': '"Windows"',
# }


cookies = {
    'language': 'en',
    'language.sig': '-goeBrIUo_00rmLK97QbPVLsLvI',
    'country': 'GB',
    'country.sig': 'Hu-L7n4Gf4ri5hrPgXIcE_eKjC4',
    'internalUser': 'false',
    'internalUser.sig': 'emYtgbC4IagMjhR7P9-PaWfiPxw',
    'GUID': '1fda0bc0-b02d-4d97-bde5-3566ca0be020|NULL|1777038617195',
    'GUID.sig': '0yXW3Yb55aHRFJKuRvzV1FLvg8Q',
    'accessToken': '86cf6c31-3fe4-11f1-97ad-59ce2fae6c32',
    'accessToken.sig': 'CBzMwHbKzcNrGMg7DYfixsxSJ-0',
    'store': 'sial',
    'OptanonAlertBoxClosed': '2026-04-24T13:50:24.946Z',
    '_gcl_au': '1.1.1122214747.1777038626',
    '_ga': 'GA1.1.166737502.1777038626',
    'zaius_js_version': '2.4.2',
    'z_idsyncs': '',
    'vtsrc': 'source%3Dgoogle%7Cmedium%3Dorganic',
    '_sfid_7064': '{%22anonymousId%22:%2279b33d9ef5dd73f4%22}',
    '_evga_05cb': '{%22uuid%22:%2279b33d9ef5dd73f4%22}',
    '_fbp': 'fb.1.1777038628017.609833002886580839',
    'rxVisitor': '1777126071506JI1GFD2IRMT5VO029DHPM9IPEDFPOQRF',
    'optimizelySession': '0',
    '_clck': 'piu8wf%5E2%5Eg5i%5E0%5E2306',
    'QSI_SI_57sUKVKAA517cJo_intercept': 'true',
    'dtCookie': 'v_4_srv_23_sn_0DE588B7384EC3578F0E4051387B0C12_perc_85282_ol_1_app-3A49e38e2e60c8cd4b_0',
    'userErpType': 'ANONYMOUS',
    'bm_mi': '4298BC79169B2DAC048C93ABF0710766~YAAQBIR7XFeMbH6dAQAA9yF+zR/hwSvXXDEUergbvS63DWfS3CPv+ikVjeA/qe0anj95sVajglNAftsv18QxsaFJwwxzYKBsa/L0EAco8p0VhpqHjaIbASDNfMswjKwKM2DRwPFm5/9whuKR2WdcwlN1RgM0aSYQ/vKo8d7GwvkbrZ0tYcyEFnSOD2GIL9E2eVl9LmlPOybniYwlEqC7mNAYbjfmu3prv2PKg/uvHetAofOUonK/n7lw7ryR6nb004jmwXoXG3ioi6VFOQE0yTXMHzip1QVL8Ymm4enxqUL7r2NnE8jq4YANkyHmdiIkTOAf54PSrnwcAd4ooBNqSKA/FAUrU/VZKbh4V921cWcSVe6yu0jAFgGchTaKIJ4zQFBmlxHYXCv2zUKHCYrY1dR8+hVlNrcOgYjgW/IlfpgrC1s3zw==~1',
    'ak_bmsc': '64CFF995A1E364A4DEE22D1051772A33~000000000000000000000000000000~YAAQBIR7XMmObH6dAQAAVy5+zR+e0lBVQNjKXvUv8OJmo60Al3PuK1maXt50Pnio/NgEWWtBrEm65qbd8dWue6/JSq4UccefQIQftZb6+sv3n+XSK8i2l/gdJH1vVwhAkcTu/Xy4LuMCPzKxDIQ+BfV19feIbqLjahudRUgysA1JiLGXX7ZiwWWAF0EUTWUBUlqlkT2lkag/kkL485XWe7lsqwOYuh1eiFeAhUx10dTSEb0z/iEMIuTDSHwnb85x8iNNIpQw33bu148ut8K0Ccfd72jKsHoDehn6k3fHItrBtnmf3LlV7/bFw30xCl0i54R/p5juBkl2ZvdxZAwrbvyU1m30r6g0L8DYUd7O8e22iUKuRFWhoh+zZJBgYhhyyGzxJWBzFr3Kf/hYRt2hstO/uvwrnguOwIIN1Y/Ynq8++q4035nbHCyxpaGF8ixHAn80zykiGU8vE23sJW3FITBbp6iaiPOY3z7OJk3VkXHoFc7nooDdScmx7kuDL/LnWt3kgvvo06U9Gw9VNE//QzU9Xl+Qaz4HbGwuYFtQ4Xu9RegANq6WYGQ2Y/z8G12zDxn0axxrvGazvwwqpOaEq4k1AzF0hlM=',
    'profileToken': 'eyJraWQiOiIxIiwiYWxnIjoiUlMyNTYiLCJ0eXAiOiJKV1QifQ.eyJpc3MiOiJodHRwOi8vYXV0aC1zZXJ2aWNlLXN2Yy5hdXRoLXNlcnZpY2Uuc3ZjLmNsdXN0ZXIubG9jYWw6ODA4MC9hdXRoIiwic3ViIjoiODZjZjZjMzEtM2ZlNC0xMWYxLTk3YWQtNTljZTJmYWU2YzMyIiwiaWF0IjoxNzc3MjY5NjczLCJleHAiOjE3Nzg1NjU2NzMsInVzZXIiOnsic0lkIjoiODZjZjZjMzEtM2ZlNC0xMWYxLTk3YWQtNTljZTJmYWU2YzMyIiwidHlwZSI6IkdVRVNUIiwibG9jYWxlIjoiZW5fR0IiLCJjb3VudHJ5IjoiR0IifSwibmJmIjoxNzc3MjY5NjczfQ.DNwjCR63MdLIH54GYo6qnHRA_jHjRUNHIJg6KNkpRi9kUVFdAYEdi7V7uUCn0S9nEvdS2X8ct_EAaFYorTNgo0grkrmdJZhicHbdyzKP8d9Z5XDfy3ZuugZUoe4FupxyAPa6cKhSXsFUWnsJ3QgwAdD3YISlbpSe3QdHB01vIr_Xdw9EgDOiSG8wGXwe0aZeLUydkXVplKMlZYUz2YMIH-gPr2euu3EhQPJR6B6SMTZpWV2kky5lOLh2mwTJahwQvGz53Jrjnd8Bd6HTZIcMYCxsZHgWWlmrVxiswi6PDPsPZFXBP4Eg7AapClvKwW2IqGUufOZcT3g31HNafwAlmA',
    'profileToken.sig': 'B1QtPCCNBLtA7rGwN_6qW_diKRA',
    'OptanonConsent': 'isGpcEnabled=0&datestamp=Mon+Apr+27+2026+11%3A31%3A16+GMT%2B0530+(India+Standard+Time)&version=202602.1.0&browserGpcFlag=0&isIABGlobal=false&hosts=&landingPath=NotLandingPage&groups=C0001%3A1%2CC0003%3A1%2CC0004%3A1%2CC0005%3A1&geolocation=GB%3BENG&AwaitingReconsent=false',
    '_rdt_uuid': '1777038626418.cb861647-e4df-4d56-98b9-9e2d4878017c',
    'vuid': '13781358-a986-4231-9475-7cd0f17bcc84%7C1777269678519',
    'fs_lua': '1.1777269678544',
    'fs_uid': '#15R99F#3575e065-8b54-41ef-8ec3-d3e45b572b52:53665f2b-defe-4cde-b5ff-8a2ed64566e4:1777269065943::6###/1808574675',
    '_ga_BQZS3WQYGJ': 'GS2.1.s1777269088$o9$g1$t1777269805$j57$l0$h1612077607',
    '_uetsid': '8d2d3b803fe411f19953d9faa872cc1f|1reyqvg|2|g5k|0|2305',
    '_uetvid': '8d2d79903fe411f1a67ecb48a706f05e|u13bon|1777126077294|1|1|bat.bing.com/p/insights/c/o',
    'bm_sv': '9952C12A5CF770A5D116E13C638A9242~YAAQIYR7XKBrQoedAQAA0BaJzR+KiDRQux4jbaAop2E4IPEd+PH4EF2l9rLEkwco/7tRLLKGUn9dAt5vNu9iAMKJ7z1MvP3lbWIXyi9y6I/sAzMkD12xZQRPgUNRSObMo4kUkz8O5QPDSoQYacKt2rp9Lwl3JhfJWdAxoCO+FjhbtjziAO3GPVVDvJTcxmtDBEnAuRoCrJpohoAUQW9OgPqXsZbYkeFXQ1AWZh28wVpXkTtvW96dOruWI7yq+QrCHwh+xRXELA==~1',
}

headers = {
    'accept': '*/*',
    'accept-language': 'en-US,en;q=0.9',
    'content-type': 'application/json',
    'origin': 'https://www.sigmaaldrich.com',
    'priority': 'u=1, i',
    'referer': 'https://www.sigmaaldrich.com/GB/en/products/analytical-chemistry/analytical-chromatography/analytical-syringes?country=GB&language=en&cmsRoute=products&cmsRoute=analytical-chemistry&cmsRoute=analytical-chromatography&cmsRoute=analytical-syringes&page=3',
    'sec-ch-ua': '"Google Chrome";v="147", "Not.A/Brand";v="8", "Chromium";v="147"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'traceparent': '00-f7e6ef7ac67bb689b74d2f80438ee622-66aa8f618e6f5a46-01',
    'tracestate': '693b3f36-e67c5af3@dtr=1;66aa8f618e6f5a46;1;49e38e2e60c8cd4b;1777126071506JI1GFD2IRMT5VO029DHPM9IPEDFPOQRF;PVUGCURDAHRLUIOBGMVALHDUMDFWVPCE-0',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36',
    'x-dtpc': '35$24628264_810h515vPVUGCURDAHRLUIOBGMVALHDUMDFWVPCE-0e0',
    'x-gql-access-token': '86cf6c31-3fe4-11f1-97ad-59ce2fae6c32',
    'x-gql-country': 'GB',
    'x-gql-guid': 'GA1.1.166737502.1777038626',
    'x-gql-language': 'en',
    'x-gql-operation-name': 'CategoryProductSearch',
    'x-gql-profile-token': 'eyJraWQiOiIxIiwiYWxnIjoiUlMyNTYiLCJ0eXAiOiJKV1QifQ.eyJpc3MiOiJodHRwOi8vYXV0aC1zZXJ2aWNlLXN2Yy5hdXRoLXNlcnZpY2Uuc3ZjLmNsdXN0ZXIubG9jYWw6ODA4MC9hdXRoIiwic3ViIjoiODZjZjZjMzEtM2ZlNC0xMWYxLTk3YWQtNTljZTJmYWU2YzMyIiwiaWF0IjoxNzc3MjI0NjI0LCJleHAiOjE3Nzg1MjA2MjQsInVzZXIiOnsic0lkIjoiODZjZjZjMzEtM2ZlNC0xMWYxLTk3YWQtNTljZTJmYWU2YzMyIiwidHlwZSI6IkdVRVNUIiwibG9jYWxlIjoiZW5fR0IiLCJjb3VudHJ5IjoiR0IifSwibmJmIjoxNzc3MjI0NjI0fQ.Whz9MVDVfAdEhKC8D00HGTv88BPv0HXKk_5UhnZdBJbqM1xQreB8yAE2PekWYJMge16OQOTs2jY3hPtCjASbEVpPnS__0aLE2n3VWnwVhXMAf1FyDRB6AbiV5oEBmX2AhTVAMoV3t4-BKFTWlGB4_ir266f5jGGuooDCrqPeR7Bk-SNiI6tv8jklzfamr33gnCFJZDzq3XY2Jl33BwwJZgejUXGsj6xCW5CuVzMMlJL_hvcA-kio1ymNGJpxlx_18t41gP1NoPbBPZBa6X2dCFllYyw38UulMH65ZRMZvms76UZmmSWX2q8PyTdcLushsvCLQLda5O7UyXnjE53rQA',
    'x-gql-requesting-website': 'SigmaAldrich',
    'x-gql-store': 'sial',
    'x-gql-user-erp-type': 'ANONYMOUS',
    # 'cookie': 'language=en; language.sig=-goeBrIUo_00rmLK97QbPVLsLvI; country=GB; country.sig=Hu-L7n4Gf4ri5hrPgXIcE_eKjC4; internalUser=false; internalUser.sig=emYtgbC4IagMjhR7P9-PaWfiPxw; GUID=1fda0bc0-b02d-4d97-bde5-3566ca0be020|NULL|1777038617195; GUID.sig=0yXW3Yb55aHRFJKuRvzV1FLvg8Q; accessToken=86cf6c31-3fe4-11f1-97ad-59ce2fae6c32; accessToken.sig=CBzMwHbKzcNrGMg7DYfixsxSJ-0; store=sial; OptanonAlertBoxClosed=2026-04-24T13:50:24.946Z; _gcl_au=1.1.1122214747.1777038626; _ga=GA1.1.166737502.1777038626; zaius_js_version=2.4.2; z_idsyncs=; vtsrc=source%3Dgoogle%7Cmedium%3Dorganic; _sfid_7064={%22anonymousId%22:%2279b33d9ef5dd73f4%22}; _evga_05cb={%22uuid%22:%2279b33d9ef5dd73f4%22}; _fbp=fb.1.1777038628017.609833002886580839; dtCookie=v_4_srv_35_sn_1B598E73484B82FA555FCC2F7B7553B7_perc_100000_ol_0_mul_1_app-3A49e38e2e60c8cd4b_1; rxVisitor=1777126071506JI1GFD2IRMT5VO029DHPM9IPEDFPOQRF; userErpType=ANONYMOUS; optimizelySession=0; _clck=piu8wf%5E2%5Eg5i%5E0%5E2306; QSI_SI_57sUKVKAA517cJo_intercept=true; bm_mi=ED9A456C2027705EE3416F76BC2C5D00~YAAQBIR7XFyg7H2dAQAAuk/Xyh/nBDucCP8D4ygU5ZLOUaVdzxlpdIbeMDZYTRkyaf5GJb/0BoKf1zjIsVaj3xdRGJgDnR6JEq2Cbv5MzaZi7LoE03HMgaDejBo7wP4Tji0ULTKxidXxrEdGTq2KsLqxteN7USEe/zQfRfYmJ5H5eVOlsmGHK4HUSiY0/Qnf9aq+Ovms+lGaOKFSq7FYC+j5m9q2Dv/zCu2Up0+6a8e694j1VMJ+FgbqfFpG1zOxKAe7jUh0QwnA3TURqAEn87uIMQ3G3bQ6wQZOsCpd6YwpQcdBe3+mfibinNULnhymPP0ZA9IxD+nI0p5A8C0LYMhzQVSh+LObST/wwUBHQh/JXvOaiQMNMMmGVFGiVbwCROa2ofYWROp6nC61TuBG2CCVdGvrBduUr7EPkBSA1d/80w7f~1; ak_bmsc=6637A6FE6AE29894A3F28CBDF2A1AE50~000000000000000000000000000000~YAAQBIR7XAWk7H2dAQAAbWHXyh+YBRQ+70cegp5a8HGOHmBabqC9OEjCvkWw1pEDJ9XI5NxLEnODm+rfhxNikQcob0juKVfV9QP9y79kIGLmfylZpJ25KpylpV+nO64Ux1gH2/YE9NApvU8kjFbDGFr5PUc03IpmCYq027PQviHTukfR/J66LcEsgcwwuL6x/eHx5X/lbl9MWA6TYVG3CJFkEu7NgsFS9mfdEiU6YT4g1fBGd0S9x4GQ7apQsQ1TzN5JjdXokSM1Ddm0WE8VSRAesAzp5esbud/nx0E62fvMiwmBLxzjr+czLtyM6ZqTOBsKG7GcZw2SirirfiE/WLZyqB9Rdp3YGEWJ7LL8reQU+WVhbBLpIMKZA6nBBnXixNoZB8kTHHcW9CkrTufe7y1HJ9563+eul0tQLMrNKXmZLUS5qA1yvCw7x37fo8u4IbF+szMkGKu0ERx1yMKxAnd9ftwUZx9Y4YmCKwb8NlMf195/+0Sj8eFfDmfoQjssm3+Hoezcn+2xqHnyxeEUsMPA7E4pUkpBkalAlJegMUSczfnpZDyAyR6rj3LvCvMZOlSMF8nBfRfumnVlpeED8oH0YqqDCifZ; profileToken=eyJraWQiOiIxIiwiYWxnIjoiUlMyNTYiLCJ0eXAiOiJKV1QifQ.eyJpc3MiOiJodHRwOi8vYXV0aC1zZXJ2aWNlLXN2Yy5hdXRoLXNlcnZpY2Uuc3ZjLmNsdXN0ZXIubG9jYWw6ODA4MC9hdXRoIiwic3ViIjoiODZjZjZjMzEtM2ZlNC0xMWYxLTk3YWQtNTljZTJmYWU2YzMyIiwiaWF0IjoxNzc3MjI0NjI0LCJleHAiOjE3Nzg1MjA2MjQsInVzZXIiOnsic0lkIjoiODZjZjZjMzEtM2ZlNC0xMWYxLTk3YWQtNTljZTJmYWU2YzMyIiwidHlwZSI6IkdVRVNUIiwibG9jYWxlIjoiZW5fR0IiLCJjb3VudHJ5IjoiR0IifSwibmJmIjoxNzc3MjI0NjI0fQ.Whz9MVDVfAdEhKC8D00HGTv88BPv0HXKk_5UhnZdBJbqM1xQreB8yAE2PekWYJMge16OQOTs2jY3hPtCjASbEVpPnS__0aLE2n3VWnwVhXMAf1FyDRB6AbiV5oEBmX2AhTVAMoV3t4-BKFTWlGB4_ir266f5jGGuooDCrqPeR7Bk-SNiI6tv8jklzfamr33gnCFJZDzq3XY2Jl33BwwJZgejUXGsj6xCW5CuVzMMlJL_hvcA-kio1ymNGJpxlx_18t41gP1NoPbBPZBa6X2dCFllYyw38UulMH65ZRMZvms76UZmmSWX2q8PyTdcLushsvCLQLda5O7UyXnjE53rQA; profileToken.sig=ecTgNq81hF0ef-ib4T29QH2NweI; OptanonConsent=isGpcEnabled=0&datestamp=Sun+Apr+26+2026+23%3A00%3A31+GMT%2B0530+(India+Standard+Time)&version=202602.1.0&browserGpcFlag=0&isIABGlobal=false&hosts=&landingPath=NotLandingPage&groups=C0001%3A1%2CC0003%3A1%2CC0004%3A1%2CC0005%3A1&geolocation=GB%3BENG&AwaitingReconsent=false; _rdt_uuid=1777038626418.cb861647-e4df-4d56-98b9-9e2d4878017c; vuid=13781358-a986-4231-9475-7cd0f17bcc84%7C1777224635519; BVImplrow=15557_2_0; fs_lua=1.1777229531008; fs_uid=#15R99F#3575e065-8b54-41ef-8ec3-d3e45b572b52:806f2aea-c976-4c1c-b891-d4247c94e1a2:1777229531008::1###/1808574659; _ga_BQZS3WQYGJ=GS2.1.s1777229574$o7$g0$t1777229579$j55$l0$h1709587671; _uetsid=8d2d3b803fe411f19953d9faa872cc1f|25rog2|2|g5j|0|2305; _uetvid=8d2d79903fe411f1a67ecb48a706f05e|u13bon|1777126077294|1|1|bat.bing.com/p/insights/c/o; bm_sv=58F16A98BAB5EF5E22EA27DA925FD513~YAAQGMJkX33572OdAQAA2lcjyx96UjeGjqwh5V4Pyu5Tao2Qd1gcExnlpZTRa/KqlxLvVdwNIx3PwdZzJTfG++OjK6NEAeWUeZnJ6+RJKeFUmxhWcH0OPYzWDYn7WLREFa5MTiZlPOwi4vUCUf1Oq7Pos33nGyPXxvD7AM5uKbtloOZrQN/uL3FG0Yrzvoyn1zP394TgP+QLeWIfZsDTlnxNuF2g+5hjLNgnVxzV5FnlXDrhQzsfDbstQynEjATzLv52mynpkQ==~1; rxvt=1777231381122|1777229232988; dtPC=35$24628264_810h515vPVUGCURDAHRLUIOBGMVALHDUMDFWVPCE-0e0',
}

params = {
    'operation': 'CategoryProductSearch',
}

jsonData = {
    'operationName': 'CategoryProductSearch',
    'variables': {
        'searchTerm': '',
        'page': 3,
        'perPage': 20,
        'sort': 'relevance',
        'selectedFacets': [
            {
                'key': 'facet_web_product_area',
                'options': [
                    'S142',
                ],
            },
        ],
        'facetSet': [
            'facet_web_comp_volume_ul',
            'facet_manufacturer_name',
            'facet_web_material_materialdesc',
            'facet_web_material_needle_shape',
            'facet_web_size_designation',
            'facet_brand',
        ],
    },
    'query': 'query CategoryProductSearch($searchTerm: String, $page: Int!, $perPage: Int!, $sort: Sort, $selectedFacets: [FacetInput!], $facetSet: [String]) {\n  getProductSearchResults(\n    input: {searchTerm: $searchTerm, pagination: {page: $page, perPage: $perPage}, sort: $sort, group: product, facets: $selectedFacets, facetSet: $facetSet}\n  ) {\n    ...CategoryProductSearchFields\n    __typename\n  }\n}\n\nfragment CategoryProductSearchFields on ProductSearchResults {\n  metadata {\n    itemCount\n    page\n    perPage\n    numPages\n    __typename\n  }\n  items {\n    ... on Product {\n      ...CategorySubstanceProductFields\n      __typename\n    }\n    __typename\n  }\n  facets {\n    key\n    numToDisplay\n    isHidden\n    isCollapsed\n    multiSelect\n    prefix\n    options {\n      value\n      count\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment CategorySubstanceProductFields on Product {\n  name\n  displaySellerName\n  productNumber\n  productKey\n  isMarketplace\n  marketplaceOfferId\n  marketplaceSellerId\n  attributes {\n    key\n    label\n    values\n    __typename\n  }\n  brand {\n    key\n    erpKey\n    name\n    color\n    __typename\n  }\n  images {\n    altText\n    smallUrl\n    mediumUrl\n    largeUrl\n    __typename\n  }\n  description\n  paMessage\n  legalName\n  legalNameSuffix\n  sdsLanguages\n  sdsPnoKey\n  __typename\n}',
}
def getPageData(url,params_data=None,cookies=None,json_data=None):
    data = requests.get(url,params=params_data,cookies=cookies,headers=headers,json=json_data)

    return data


def extractJsonData(url):
    try:
        data = getPageData(url)
        if data.status_code == 200:
            root = html.fromstring(data.text)
            scriptdatastr = root.xpath('string(//script[contains(@id,"__NEXT_DATA__")])')
            finaljsondata = json.loads(scriptdatastr.strip())
            return finaljsondata
        else:
            print(data.status_code)
    except Exception as e:
        print(f"Error :  {e} - url : {url}")


def getPerPageJsonDataFromApi(url,page,id):
    try:
        jsonData['variables']['page'] = int(page)
        jsonData['variables']['selectedFacets'][0]['options'][0] = id
      
        data = requests.post("https://www.sigmaaldrich.com/api",params=params,headers=headers,cookies=cookies,json=jsonData)
        # print(f" data : {data}")
        if data.status_code == 200:
            extractjsondata = json.loads(data.text)
            return extractjsondata
        else:
            print(data.status_code)
    except Exception as e:
        print(f"Error :  {e} - url : {url}")


# jdata = getPerPageJsonDataFromApi("https://www.sigmaaldrich.com/api",1)
# print(jdata)