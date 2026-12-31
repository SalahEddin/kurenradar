# bol Offer API: what changes from v10 to v11

bol removes Offer API v10 on **1 February 2027** and advises finishing the move by mid-January ([announcement](https://developers.bol.com/en/news/reminder-offers-api-v10-will-be-discontinued-on-february-1-2027/)). Only offers are affected. Most other Retailer API calls stay on v10.

Generated on 31 December 2026 from bol's published specs, using [specdiff.py](specdiff.py). Its first lines explain how to run it again. "Required" can apply to only one variant of an object, such as `condition`, so check [bol's v11 documentation](https://api.bol.com/registry/redoc/offers/offers-v11.html) before you change code.

**The export and the unpublished-offers report stop too.** bol's notices don't name them, but its v10 specification marks all ten offer calls as deprecated, including these. v11 has neither.

Two changes the tables don't show:

- `Accept` and `Content-Type` become `application/vnd.retailer.v11+json`.
- Creating, changing and deleting an offer now finishes straight away, so there is no process status to poll.

## Calls that disappear

- `GET /retailer/offers/export/{report-id}`
- `GET /retailer/offers/unpublished/{report-id}`
- `POST /retailer/offers/export`
- `POST /retailer/offers/unpublished`
- `PUT /retailer/offers/{offer-id}`
- `PUT /retailer/offers/{offer-id}/price`
- `PUT /retailer/offers/{offer-id}/stock`

## New calls

- `GET /retailer/offers`
- `GET /retailer/offers/{offer-id}/not-for-sale-reasons`
- `PATCH /retailer/offers/{offer-id}`

## `DELETE /retailer/offers/{offer-id}`

Answers: 202, 400 → 204, 400, 403, 500, 503, 504

| Response | Field | Details |
|---|---|---|
| removed | `createTimestamp` | string, required |
| removed | `description` | string, required |
| removed | `entityId` | string |
| removed | `errorMessage` | string |
| removed | `eventType` | string, required |
| removed | `links` | array, required |
| removed | `links[].deprecation` | string |
| removed | `links[].href` | string |
| removed | `links[].hreflang` | string |
| removed | `links[].name` | string |
| removed | `links[].profile` | string |
| removed | `links[].templated` | boolean |
| removed | `links[].title` | string |
| removed | `links[].type` | string |
| removed | `processStatusId` | string |
| removed | `status` | string: PENDING, SUCCESS, FAILURE, TIMEOUT, required |

## `GET /retailer/offers/{offer-id}`

Answers: 200, 404 → 200, 400, 403, 404, 500, 503, 504

| Response | Field | Details |
|---|---|---|
| removed | `condition.name` | string: NEW, AS_NEW, GOOD, REASONABLE, MODERATE, required |
| removed | `fulfilment.deliveryCode` | string: 24uurs-23, 24uurs-22, 24uurs-21, 24uurs-20, 24uurs-19, 24uurs-18, 24uurs-17, 24uurs-16, 24uurs-15, 24uurs-14, 24uurs-13, 24uurs-12, 1-2d, 2-3d, 3-5d, 4-8d, 1-8d, MijnLeverbelofte, VVB |
| removed | `notPublishableReasons` | array, required |
| removed | `notPublishableReasons[].code` | string, required |
| removed | `notPublishableReasons[].description` | string, required |
| removed | `store` | object, required |
| removed | `store.productTitle` | string |
| removed | `store.visible` | array, required |
| removed | `store.visible[].countryCode` | string, required |
| added | `condition.grade` | string: A, B, C, required |
| added | `condition.margin` | boolean, required |
| added | `condition.state` | string: AS_NEW, GOOD, REASONABLE, MODERATE, required |
| added | `countryAvailabilities` | array |
| added | `countryAvailabilities[].countryCode` | string: NL, BE, required |
| added | `countryAvailabilities[].forSale` | boolean |
| added | `fulfilment.deliveryPromise` | object |
| added | `fulfilment.deliveryPromise.maximumDaysToCustomer` | integer, required |
| added | `fulfilment.deliveryPromise.minimumDaysToCustomer` | integer, required |
| added | `fulfilment.deliveryPromise.ultimateOrderTime` | string |
| added | `fulfilment.schedule` | string: BOL_DELIVERY_PROMISE, MY_DELIVERY_PROMISE, SHIPPING_VIA_BOL |
| added | `lastModifiedDateTime` | string, required |
| added | `product` | object |
| added | `product.bolProductId` | string |
| changed | `condition` | object, required → object, required |
| changed | `condition.category` | string: NEW, SECONDHAND → string: NEW, SECONDHAND, REFURBISHED, required |
| changed | `ean` | string, required → string |
| changed | `stock` | object, required → object |
| changed | `stock.managedByRetailer` | boolean, required → boolean |

## `POST /retailer/offers`

Answers: 202, 400 → 201, 400, 403, 409, 500, 503, 504

| Request | Field | Details |
|---|---|---|
| removed | `condition.name` | string: NEW, AS_NEW, GOOD, REASONABLE, MODERATE, required |
| removed | `fulfilment.deliveryCode` | string: 24uurs-23, 24uurs-22, 24uurs-21, 24uurs-20, 24uurs-19, 24uurs-18, 24uurs-17, 24uurs-16, 24uurs-15, 24uurs-14, 24uurs-13, 24uurs-12, 1-2d, 2-3d, 3-5d, 4-8d, 1-8d, MijnLeverbelofte, VVB |
| added | `condition.grade` | string: A, B, C, required |
| added | `condition.margin` | boolean, required |
| added | `condition.state` | string: AS_NEW, GOOD, REASONABLE, MODERATE, required |
| added | `countryAvailabilities` | array |
| added | `countryAvailabilities[].countryCode` | string: NL, BE, required |
| added | `fulfilment.deliveryPromise` | object |
| added | `fulfilment.deliveryPromise.maximumDaysToCustomer` | integer, required |
| added | `fulfilment.deliveryPromise.minimumDaysToCustomer` | integer, required |
| added | `fulfilment.deliveryPromise.ultimateOrderTime` | string |
| added | `fulfilment.schedule` | string: BOL_DELIVERY_PROMISE, MY_DELIVERY_PROMISE, SHIPPING_VIA_BOL |
| changed | `condition.category` | string: NEW, SECONDHAND → string: NEW, SECONDHAND, REFURBISHED, required |
| changed | `fulfilment` | object, required → object, required |
| changed | `pricing` | object, required → object, required |
| changed | `stock` | object, required → object |

| Response | Field | Details |
|---|---|---|
| removed | `createTimestamp` | string, required |
| removed | `description` | string, required |
| removed | `entityId` | string |
| removed | `errorMessage` | string |
| removed | `eventType` | string, required |
| removed | `links` | array, required |
| removed | `links[].deprecation` | string |
| removed | `links[].href` | string |
| removed | `links[].hreflang` | string |
| removed | `links[].name` | string |
| removed | `links[].profile` | string |
| removed | `links[].templated` | boolean |
| removed | `links[].title` | string |
| removed | `links[].type` | string |
| removed | `processStatusId` | string |
| removed | `status` | string: PENDING, SUCCESS, FAILURE, TIMEOUT, required |
| added | `offerId` | string |
