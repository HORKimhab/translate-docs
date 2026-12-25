> ការបកប្រែនេះមិនមែនជាការបកប្រែផ្លូវការទេ។ បើមានចំណុចខុសគ្នា សូមយកឯកសារដើមជាគោល។
>
> ឯកសារដើម៖ [Invariant Checking](https://xrpl.org/docs/concepts/consensus-protocol/invariant-checking) ដោយ XRP Ledger Foundation and contributors (XRPL.org)។ អាជ្ញាប័ណ្ណ៖ MIT, Copyright (c) 2023 XRP Ledger Foundation and contributors។ កាលបរិច្ឆេទបកប្រែ៖ 2026-12-25។

<a id="part-text"></a>

យល់ដឹងថាការពិនិត្យលក្ខខណ្ឌថេរ (invariant checking) ជាអ្វី ហេតុអ្វីបានជាវាមាន វាដំណើរការដោយរបៀបណា និងការពិនិត្យលក្ខខណ្ឌថេរណាខ្លះកំពុងសកម្ម។

<a id="part-invariant-checking"></a>

# ការពិនិត្យលក្ខខណ្ឌថេរ (Invariant Checking)

ការពិនិត្យលក្ខខណ្ឌថេរ គឺជាមុខងារសុវត្ថិភាពមួយរបស់ XRP Ledger។ វាមានសំណុំការពិនិត្យមួយ ដាច់ដោយឡែកពីដំណើរការប្រតិបត្តិការ (transaction) ធម្មតា ដែលធានាថា *លក្ខខណ្ឌថេរ* (invariant) មួយចំនួននៅតែពិតសម្រាប់ប្រតិបត្តិការទាំងអស់។

ដូចមុខងារសុវត្ថិភាពជាច្រើនដែរ យើងទាំងអស់គ្នាសង្ឃឹមថា ការពិនិត្យលក្ខខណ្ឌថេរមិនដែលត្រូវធ្វើអ្វីពិតប្រាកដឡើយ។ ប៉ុន្តែ ការយល់ដឹងពីលក្ខខណ្ឌថេររបស់ XRP Ledger អាចមានប្រយោជន៍ ព្រោះវាកំណត់ដែនកំណត់តឹងរ៉ឹងលើដំណើរការប្រតិបត្តិការរបស់ XRP Ledger ហើយក៏ដើម្បីស្គាល់បញ្ហា ក្នុងករណីដែលមិនទំនងកើតមាន ដែលប្រតិបត្តិការមួយបរាជ័យដោយសារវាបំពានការពិនិត្យលក្ខខណ្ឌថេរ។

ការពិនិត្យលក្ខខណ្ឌថេរមិនគួរត្រូវប្រើដល់ (trigger) ទេ ប៉ុន្តែវាធានាបូរណភាពរបស់ XRP Ledger ពីកំហុសកម្មវិធី (bug) ដែលមិនទាន់រកឃើញ ឬសូម្បីតែមិនទាន់កើតមាន។

<a id="part-why-it-exists"></a>

## ហេតុអ្វីបានជាវាមាន (Why it Exists)

- កូដប្រភពសម្រាប់ XRP Ledger ស្មុគស្មាញ និងធំធេង។ មានលទ្ធភាពខ្ពស់ដែលកូដអាចដំណើរការមិនត្រឹមត្រូវ។
- ផលខូចខាតនៃការអនុវត្តប្រតិបត្តិការមិនត្រឹមត្រូវមានកម្រិតខ្ពស់ ហើយមិនអាចទទួលយកបានតាមស្តង់ដារណាទាំងអស់។

ជាក់លាក់ ការអនុវត្តប្រតិបត្តិការមិនត្រឹមត្រូវ អាចបង្កើតទិន្នន័យគ្មានសុពលភាព ឬខូច ដែលក្រោយមកធ្វើឱ្យម៉ាស៊ីនមេ (server) ក្នុងបណ្តាញគាំងជាប់រហូត ដោយនាំវាទៅស្ថានភាព "មិនអាចមាន (impossible)" ដែលអាចបញ្ឈប់បណ្តាញទាំងមូល។

ការដំណើរការប្រតិបត្តិការមិនត្រឹមត្រូវ នឹងធ្វើឱ្យខូចតម្លៃនៃទំនុកចិត្តលើ XRP Ledger។ ការពិនិត្យលក្ខខណ្ឌថេរផ្តល់តម្លៃដល់ XRP Ledger ទាំងមូល ព្រោះវាបន្ថែមលក្ខណៈភាពអាចទុកចិត្តបាន (reliability)។

<a id="part-how-it-works"></a>

## របៀបដែលវាដំណើរការ (How it Works)

កម្មវិធីពិនិត្យលក្ខខណ្ឌថេរ (invariant checker) គឺជាស្រទាប់កូដទីពីរ ដែលដំណើរការដោយស្វ័យប្រវត្តិក្នុងពេលជាក់ស្តែង ក្រោយប្រតិបត្តិការនីមួយៗ។ មុនពេលលទ្ធផលនៃប្រតិបត្តិការត្រូវបានកត់ចូលបញ្ជីកត់ត្រា (ledger) កម្មវិធីពិនិត្យលក្ខខណ្ឌថេរពិនិត្យភាពត្រឹមត្រូវ (correctness) នៃការផ្លាស់ប្តូរទាំងនោះ។ បើលទ្ធផលនៃប្រតិបត្តិការនឹងបំពានច្បាប់តឹងរ៉ឹងណាមួយរបស់ XRP Ledger កម្មវិធីពិនិត្យលក្ខខណ្ឌថេរបដិសេធប្រតិបត្តិការនោះ។ ប្រតិបត្តិការដែលត្រូវបានបដិសេធតាមរបៀបនេះ មាន [កូដលទ្ធផល (result code)](https://xrpl.org/docs/references/protocol/transactions/transaction-results) `tecINVARIANT_FAILED` ហើយត្រូវបានដាក់បញ្ចូលក្នុងបញ្ជីកត់ត្រាដោយគ្មានផលប៉ះពាល់។

ដើម្បីដាក់បញ្ចូលប្រតិបត្តិការក្នុងបញ្ជីកត់ត្រាជាមួយកូដប្រភេទ `tec` ត្រូវការដំណើរការអប្បបរមាខ្លះ។ បើដំណើរការអប្បបរមានេះនៅតែបំពានលក្ខខណ្ឌថេរ ប្រតិបត្តិការបរាជ័យជាមួយកូដ `tefINVARIANT_FAILED` វិញ ហើយមិនត្រូវបានដាក់បញ្ចូលក្នុងបញ្ជីកត់ត្រាទាល់តែសោះ។

<a id="part-active-invariants"></a>

## លក្ខខណ្ឌថេរសកម្ម (Active Invariants)

[កូដប្រភព (Source)](https://github.com/XRPLF/xrpld/blob/release/3.4.x/include/xrpl/tx/invariants/InvariantCheck.h)

XRP Ledger ពិនិត្យលក្ខខណ្ឌថេរខាងក្រោមទាំងអស់លើប្រតិបត្តិការនីមួយៗ៖

- [ការពិនិត្យកម្រៃប្រតិបត្តិការ](#part-active-invariants)
- [XRP មិនត្រូវបានបង្កើត](#part-active-invariants)
- [ឫសគណនីមិនត្រូវបានលុប](#part-active-invariants)
- [ការពិនិត្យសមតុល្យ XRP](#part-active-invariants)
- [ប្រភេទធាតុបញ្ជីកត់ត្រាត្រូវគ្នា](#part-active-invariants)
- [គ្មានខ្សែទំនុកចិត្ត XRP](#part-active-invariants)
- [គ្មានការដាក់ទិញលក់មិនត្រឹមត្រូវ](#part-active-invariants)
- [គ្មានការតម្កល់ប្រាក់សូន្យ](#part-active-invariants)
- [ឫសគណនីថ្មីមានសុពលភាព](#part-active-invariants)

<a id="transaction-fee-check"></a>

### ការពិនិត្យកម្រៃប្រតិបត្តិការ (Transaction Fee Check)

- **លក្ខខណ្ឌថេរ៖**
    - បរិមាណ [ថ្លៃប្រតិបត្តិការ (transaction cost)](https://xrpl.org/docs/concepts/transactions/transaction-cost) មិនត្រូវអវិជ្ជមានឡើយ ហើយក៏មិនត្រូវធំជាងថ្លៃដែលបានបញ្ជាក់ក្នុងប្រតិបត្តិការដែរ។

<a id="xrp-not-created"></a>

### XRP មិនត្រូវបានបង្កើត (XRP Not Created)

- **លក្ខខណ្ឌថេរ៖**
    - ប្រតិបត្តិការមួយមិនត្រូវបង្កើត XRP ទេ ហើយគួរតែបំផ្លាញតែ [ថ្លៃប្រតិបត្តិការ](https://xrpl.org/docs/concepts/transactions/transaction-cost) XRP ប៉ុណ្ណោះ។

<a id="account-roots-not-deleted"></a>

### ឫសគណនីមិនត្រូវបានលុប (Account Roots Not Deleted)

- **លក្ខខណ្ឌថេរ៖**
    - [គណនី (account)](https://xrpl.org/docs/concepts/accounts) មួយមិនអាចត្រូវបានលុបចេញពីបញ្ជីកត់ត្រា លើកលែងតែដោយ [ប្រតិបត្តិការ AccountDelete (AccountDelete transaction)](https://xrpl.org/docs/references/protocol/transactions/types/accountdelete)។
    - ប្រតិបត្តិការ AccountDelete ដែលជោគជ័យ តែងតែលុបគណនី 1 គត់។

<a id="xrp-balance-checks"></a>

### ការពិនិត្យសមតុល្យ XRP (XRP Balance Checks)

- **លក្ខខណ្ឌថេរ៖**
    - សមតុល្យ XRP របស់គណនីមួយត្រូវតែជាប្រភេទ XRP ហើយមិនអាចតិចជាង 0 ឬច្រើនជាង [១០០ ពាន់លាន XRP គត់](https://github.com/XRPLF/xrpld/blob/5b6e8b6f93b19c1e3f6a3467a25639031d9d9a53/include/xrpl/protocol/SystemParameters.h#L23-L33)។

<a id="ledger-entry-types-match"></a>

### ប្រភេទធាតុបញ្ជីកត់ត្រាត្រូវគ្នា (Ledger Entry Types Match)

- **លក្ខខណ្ឌថេរ៖**
    - ធាតុបញ្ជីកត់ត្រា (ledger entry) ដែលបានកែប្រែ គួរមានប្រភេទត្រូវគ្នា ហើយធាតុដែលបានបន្ថែមគួរជា [ប្រភេទមានសុពលភាព](https://xrpl.org/docs/references/protocol/ledger-data/ledger-entry-types)។

<a id="no-xrp-trust-lines"></a>

### គ្មានខ្សែទំនុកចិត្ត XRP (No XRP Trust Lines)

- **លក្ខខណ្ឌថេរ៖**
    - [ខ្សែទំនុកចិត្ត (trust line)](https://xrpl.org/docs/concepts/tokens/fungible-tokens) ដែលប្រើ XRP មិនត្រូវបានអនុញ្ញាតទេ។

<a id="no-bad-offers"></a>

### គ្មានការដាក់ទិញលក់មិនត្រឹមត្រូវ (No Bad Offers)

- **លក្ខខណ្ឌថេរ៖**
    - [ការដាក់ទិញលក់ (offer)](https://xrpl.org/docs/references/protocol/ledger-data/ledger-entry-types/offer) គួរមានបរិមាណមិនអវិជ្ជមាន ហើយមិនត្រូវជា XRP ទៅ XRP ទេ។

<a id="no-zero-escrow"></a>

### គ្មានការតម្កល់ប្រាក់សូន្យ (No Zero Escrow)

- **លក្ខខណ្ឌថេរ៖**
    - ធាតុ [ការតម្កល់ប្រាក់ (escrow)](https://xrpl.org/docs/references/protocol/ledger-data/ledger-entry-types/escrow) មួយត្រូវតែមានច្រើនជាង 0 XRP និងតិចជាង ១០០ ពាន់លាន XRP។

<a id="valid-new-account-root"></a>

### ឫសគណនីថ្មីមានសុពលភាព (Valid New Account Root)

- **លក្ខខណ្ឌថេរ៖**
    - [ឫសគណនី (account root)](https://xrpl.org/docs/references/protocol/ledger-data/ledger-entry-types/accountroot) ថ្មីមួយត្រូវតែជាលទ្ធផលនៃការទូទាត់។
    - ឫសគណនីថ្មីមួយត្រូវតែមាន [លេខលំដាប់ (sequence)](https://xrpl.org/docs/references/protocol/data-types/basic-data-types#account-sequence) ចាប់ផ្តើមត្រឹមត្រូវ។
    - ប្រតិបត្តិការមួយមិនត្រូវបង្កើត [គណនី](https://xrpl.org/docs/concepts/accounts) ថ្មីលើសពីមួយទេ។

### ទំព័រ NFToken មានសុពលភាព (ValidNFTokenPage)

<a id="part-active-invariants-2"></a>

- **លក្ខខណ្ឌថេរ៖**
    - ចំនួន NFT ដែលបានបង្កើត (minted) ឬដុតចោល (burned) អាចផ្លាស់ប្តូរបានតែដោយប្រតិបត្តិការ `NFTokenMint` ឬ `NFTokenBurn` ប៉ុណ្ណោះ។
    - ប្រតិបត្តិការ NFTokenMint ដែលជោគជ័យ ត្រូវតែបង្កើនចំនួន NFT។
    - ប្រតិបត្តិការ NFTokenMint ដែលបរាជ័យ មិនត្រូវផ្លាស់ប្តូរចំនួន NFT ដែលបានបង្កើតទេ។
    - ប្រតិបត្តិការ NFTokenMint មិនអាចផ្លាស់ប្តូរចំនួន NFT ដែលបានដុតចោលទេ។
    - ប្រតិបត្តិការ NFTokenBurn ដែលជោគជ័យ ត្រូវតែបង្កើនចំនួន NFT ដែលបានដុតចោល។
    - ប្រតិបត្តិការ NFTokenBurn ដែលបរាជ័យ មិនត្រូវផ្លាស់ប្តូរចំនួន NFT ដែលបានដុតចោលទេ។
    - ប្រតិបត្តិការ NFTokenBurn មិនអាចផ្លាស់ប្តូរចំនួន NFT ដែលបានបង្កើតទេ។

### ការតាមដានចំនួន NFToken (NFTokenCountTracking)

- **លក្ខខណ្ឌថេរ៖**
    - ទំព័រត្រូវបានភ្ជាប់ជាមួយម្ចាស់ត្រឹមត្រូវ។
    - ទំព័រត្រូវបានរៀបតាមលំដាប់ត្រឹមត្រូវ រវាងតំណបន្ទាប់ និងតំណមុន។
    - ទំព័រមានចំនួន NFT ដែលមានសុពលភាព។
    - NFT លើទំព័រនេះមិនមែនជារបស់ទំព័រទាបជាង ឬខ្ពស់ជាងទេ។
    - NFT ត្រូវបានតម្រៀបត្រឹមត្រូវលើទំព័រ។
    - URI នីមួយៗ បើមាន មិនទទេ។

<a id="part-see-also"></a>

## សូមមើលផងដែរ (See Also)

- **កំណត់ហេតុបណ្តាញ (Blog)៖**
    - [ការពារបញ្ជីកត់ត្រា៖ ការពិនិត្យលក្ខខណ្ឌថេរ (Protecting the Ledger: Invariant Checking)](https://xrpl.org/blog/2017/invariant-checking)

- **ឃ្លាំងកូដ (Repository)៖**
    - [InvariantCheck.h](https://github.com/XRPLF/xrpld/blob/release/3.4.x/include/xrpl/tx/invariants/InvariantCheck.h)
    - [InvariantCheck.cpp](https://github.com/XRPLF/xrpld/blob/release/3.4.x/src/libxrpl/tx/invariants/InvariantCheck.cpp)
    - [XRPAmount.h](https://github.com/XRPLF/xrpld/blob/release/3.4.x/include/xrpl/protocol/XRPAmount.h)

<a id="source-reference"></a>

## ឯកសារយោងដើម (Original Reference)

XRP Ledger Foundation and contributors (XRPL.org), "Invariant Checking," [https://xrpl.org/docs/concepts/consensus-protocol/invariant-checking](https://xrpl.org/docs/concepts/consensus-protocol/invariant-checking), accessed 2026-12-25.
