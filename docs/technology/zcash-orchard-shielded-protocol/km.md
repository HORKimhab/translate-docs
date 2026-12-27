> ការបកប្រែនេះមិនមែនជាការបកប្រែផ្លូវការទេ។ បើមានចំណុចខុសគ្នា សូមយកឯកសារដើមជាគោល។
>
> ឯកសារដើម៖ [ZIP 224: Orchard Shielded Protocol](https://zips.z.cash/zip-0224) ដោយ Daira-Emma Hopwood, Jack Grigg, Sean Bowe, Kris Nuttycombe, Ying Tong Lai (Zcash Improvement Proposals)។ អាជ្ញាប័ណ្ណ៖ MIT, Copyright (c) 2016-2020 The Zcash Core developers។ កាលបរិច្ឆេទបកប្រែ៖ 2026-12-27។

<a id="part-zip-224-orchard-shielded-protocol"></a>

# ZIP 224៖ ពិធីការបាំង Orchard (ZIP 224: Orchard Shielded Protocol)

| ព័ត៌មាន | តម្លៃ |
|---|---|
| ZIP | 224 |
| ចំណងជើង | ពិធីការបាំង Orchard |
| ម្ចាស់ឯកសារ | Daira-Emma Hopwood \<daira@jacaranda.org\>, Jack Grigg \<thestr4d@gmail.com\>, Sean Bowe \<ewillbefull@gmail.com\>, Kris Nuttycombe \<kris@nutty.land\> |
| អ្នកនិពន្ធដើម | Ying Tong Lai |
| ស្ថានភាព | ស្ថាពរ |
| ប្រភេទ | ការឯកភាពគ្នា |
| បង្កើតនៅ | 2021-02-27 |
| អាជ្ញាប័ណ្ណ | MIT |
| ពិភាក្សានៅ | [https://github.com/zcash/zips/issues/435](https://github.com/zcash/zips/issues/435) |

<a id="part-terminology"></a>

## វាក្យសព្ទ (Terminology)

ពាក្យគន្លឹះ "ត្រូវតែ (MUST)" និង "គួរ (SHOULD)" ក្នុងឯកសារនេះ ត្រូវបកស្រាយតាមការពិពណ៌នាក្នុង BCP 14 [1] នៅពេល និងតែនៅពេលដែលវាលេចឡើងជាអក្សរធំទាំងអស់ប៉ុណ្ណោះ។

ពាក្យ "បណ្តាញសាកល្បង (Testnet)" និង "បណ្តាញមេ (Mainnet)" ត្រូវបកស្រាយតាមការពិពណ៌នាក្នុងផ្នែកទី 3.12 នៃលក្ខណៈបច្ចេកទេសពិធីការ Zcash (Zcash Protocol Specification) [5]។

<a id="part-abstract"></a>

## សង្ខេប (Abstract)

ឯកសារនេះស្នើពិធីការបាំង (shielded protocol) Orchard ដែលកំណត់អាងបាំង (shielded pool) ថ្មីមួយ ដែលមានសោចំណាយ (spending key) និងអាសយដ្ឋានទូទាត់ (payment address) ដែលងាយសម្របទៅនឹងការកែលម្អលទ្ធភាពពង្រីក (scalability) នាពេលអនាគត។

<a id="part-motivation"></a>

## ការជំរុញចិត្ត (Motivation)

បច្ចុប្បន្ន Zcash មានពិធីការបាំងសកម្មពីរ និងអាងបាំងដែលពាក់ព័ន្ធ៖

- ពិធីការបាំង Sprout (ផ្អែកលើឯកសារ Zerocash ដោយមានការកែលម្អ និងការជួសជុលសុវត្ថិភាព [21]) ដែលគិតត្រឹមខែកុម្ភៈ ឆ្នាំ២០២១ គឺជាអាងបាំង "កំពុងបិទ" ដែលមិនអាចផ្ញើ ZEC ថ្មីចូលបានទេ។
- ពិធីការបាំង Sapling ដែលរួមមានការកែលម្អមុខងារជាច្រើន និងដំណើរការប្រសើរឡើងច្រើនលំដាប់នៃទំហំ ហើយគិតត្រឹមខែកុម្ភៈ ឆ្នាំ២០២១ គឺជាអាងបាំង "សកម្ម"។

ពិធីការបាំងទាំងពីរនេះជួបបញ្ហាពីរ៖

- ទាំង Sprout ទាំង Sapling មិនត្រូវគ្នានឹងបច្ចេកទេសពង្រីកដ៏មានប្រសិទ្ធភាពដែលគេស្គាល់ទេ។ ភស្តុតាងចំណេះដឹងសូន្យដែលហៅខ្លួនឯង (recursive zero-knowledge proof) (ដែលភស្តុតាងមួយផ្ទៀងផ្ទាត់ករណីមុនរបស់ខ្លួនវា រួមជាមួយស្ថានភាព (state) ថ្មី) ដែលសមស្របសម្រាប់ដាក់ឱ្យដំណើរការក្នុងខ្សែសង្វាក់ប្លុក (block chain) ដូចជា Zcash ត្រូវការវដ្តនៃខ្សែកោងអេលីប (elliptic curve)។ ពិធីការ Sprout មិនប្រើខ្សែកោងអេលីបទេ ដូច្នេះតាមធម្មជាតិវាជាពិធីការដែលគ្មានប្រសិទ្ធភាពក្នុងការអនុវត្តខាងក្នុងសៀគ្វី (circuit) ចំណែកពិធីការ Sapling ប្រើខ្សែកោងដែលគេមិនស្គាល់វិធីណាមួយ ក្នុងការបង្កើតវដ្តខ្សែកោង (curve cycle) ដ៏មានប្រសិទ្ធភាព (ឬផ្លូវទៅកាន់វដ្តបែបនេះ) ឡើយ។

- សៀគ្វី Sprout និង Sapling ត្រូវបានអនុវត្តដោយប្រើប្រព័ន្ធភស្តុតាង (proving system) (Groth16) ដែលត្រូវការ "ការរៀបចំដែលត្រូវទុកចិត្ត (trusted setup)"៖ ប៉ារ៉ាម៉ែត្រសៀគ្វីគឺជាខ្សែអក្សរយោងដែលមានរចនាសម្ព័ន្ធ (Structured Reference String ឬ SRS) ដែលមានរចនាសម្ព័ន្ធលាក់ ហើយប្រសិនបើគេដឹងរចនាសម្ព័ន្ធនោះ គេអាចប្រើវាបង្កើតភស្តុតាងក្លែងក្លាយ ហើយដូច្នេះក្លែងបន្លំប្រាក់ (counterfeit) បាន។ ក្នុងការអនុវត្តជាក់ស្តែង ប៉ារ៉ាម៉ែត្រត្រូវបានបង្កើតដោយប្រើការគណនាពហុភាគី (multiparty computation ឬ MPC) ដែលដរាបណាអ្នកចូលរួមយ៉ាងហោចណាស់ម្នាក់ស្មោះត្រង់ (honest) ហើយមិនត្រូវបានលួចគ្រប់គ្រង រចនាសម្ព័ន្ធលាក់នោះមិនអាចទាញយកមកវិញបានទេ។ MPC ផ្ទាល់បានប្រសើរឡើងតាមពេលវេលា (Zcash មានអ្នកចូលរួម ៦ ក្នុង MPC របស់ Sprout និងប្រហែល ៩០ ក្នុងមួយជុំ (round) ក្នុង MPC របស់ Sapling ពីរឆ្នាំក្រោយមក [2]) ប៉ុន្តែការបង្កើតប៉ារ៉ាម៉ែត្រទាំងនេះនៅតែជាចំណុចហានិភ័យ (risk) ក្នុងពិធីការ។ ឧទាហរណ៍ ប្រព័ន្ធភស្តុតាងដើមដែលប្រើសម្រាប់សៀគ្វី Sprout (BCTV14) មានកំហុសមួយ ដែលធ្វើឱ្យពិធីការបាំង Sprout ងាយរងគ្រោះពីការក្លែងបន្លំប្រាក់ [3] ដែលត្រូវដោះស្រាយដោយប្តូរប្រព័ន្ធភស្តុតាង និងដំណើរការ MPC ថ្មី។

ដូច្នេះ យើងមានហេតុផលជំរុញឱ្យដាក់ដំណើរការពិធីការបាំងថ្មីមួយ ដែលរចនាជុំវិញវដ្តខ្សែកោង ដោយប្រើប្រព័ន្ធភស្តុតាងដែលទាំងងាយសម្របទៅនឹងការហៅខ្លួនឯង (recursion) និងមិនត្រូវការ SRS។

<a id="part-specification"></a>

## លក្ខណៈបច្ចេកទេស (Specification)

ពិធីការ Orchard ត្រូវតែ (MUST) អនុវត្តតាមការបញ្ជាក់ក្នុងលក្ខណៈបច្ចេកទេសពិធីការ Zcash [4]។

ដោយសារពិធីការ Orchard ភាគច្រើនធ្វើតាមការរចនារបស់ពិធីការ Sapling យើងផ្តល់នៅទីនេះនូវបញ្ជីភាពខុសគ្នា ដោយមានសេចក្តីយោងទៅលក្ខណៈបច្ចេកទេសជាបទដ្ឋាន (normative specification) របស់វា និងហេតុផលនៃការរចនា (design rationale) ដែលពាក់ព័ន្ធ។

### ខ្សែកោង (Curves)

ពិធីការ Orchard ប្រើវដ្តខ្សែកោង Pallas / Vesta ជំនួស BLS12-381 និងខ្សែកោងបង្កប់ (embedded curve) Jubjub របស់វា៖

- Pallas ត្រូវបានប្រើជា "ខ្សែកោងកម្មវិធី (application curve)" ដែលពិធីការ Orchard ផ្ទាល់ត្រូវបានអនុវត្តលើវា (ប្រៀបធៀបនឹង Jubjub)។
- Vesta ត្រូវបានប្រើជា "ខ្សែកោងសៀគ្វី (circuit curve)"។ កាយស្កាលែ (scalar field) របស់វា (ដែលជាកាយគោល (base field) របស់ Pallas) គឺជាប្រភេទ "ពាក្យ (word)" ដែលសៀគ្វីត្រូវបានអនុវត្តលើវា (ប្រៀបធៀបនឹង BLS12-381)។

យើងប្រើក្បួនដោះស្រាយ (algorithm) "SWU សម្រួល (simplified SWU)" ដើម្បីកំណត់ `GroupHash` ដែលមិនចេះបរាជ័យ (infallible) ជំនួសយន្តការផ្អែកលើ BLAKE2s ដែលអាចបរាជ័យ (fallible) ដែលប្រើសម្រាប់ Sapling។ វាមានគោលបំណងធ្វើតាម (កំណែទី 10 នៃ) សេចក្តីព្រាងអ៊ីនធឺណិត (Internet Draft) របស់ IETF ស្តីពីការហាសទៅខ្សែកោង (hash-to-curve) [33] (ប៉ុន្តែលក្ខណៈបច្ចេកទេសពិធីការមានអាទិភាព ក្នុងករណីមានភាពខុសគ្នាណាមួយ)។

វត្តមាននៃវដ្តខ្សែកោងគឺជាជម្រើសរចនាដោយចេតនាច្បាស់លាស់។ សំណើ (proposal) នេះប្រើតែពាក់កណ្តាលនៃវដ្តប៉ុណ្ណោះ (Pallas ជាខ្សែកោងបង្កប់របស់ Vesta)។ គេរំពឹងថា វដ្តពេញលេញនឹងត្រូវបានប្រើប្រាស់ដោយបច្ចុប្បន្នភាពពិធីការនាពេលអនាគត។

- លក្ខណៈបច្ចេកទេសខ្សែកោង៖ [15]
- `GroupHash`៖ [16]
- ភស្តុតាងគាំទ្រ៖ [34]

### ប្រព័ន្ធភស្តុតាង (Proving system)

Orchard ប្រើប្រព័ន្ធភស្តុតាង Halo 2 [23] ជាមួយការបំប្លែងជានព្វន្ត (arithmetization) បែប PLONK (PLONKish) [22] ជំនួស Groth16 និង R1CS។

សំណើនេះមិនប្រើការគាំទ្ររបស់ Halo 2 សម្រាប់ភស្តុតាងដែលហៅខ្លួនឯងទេ ប៉ុន្តែគេរំពឹងថាវានឹងត្រូវបានប្រើប្រាស់ដោយបច្ចុប្បន្នភាពពិធីការនាពេលអនាគត។

### សៀគ្វី (Circuit)

Orchard ប្រើសៀគ្វីតែមួយសម្រាប់ទាំងការចំណាយ (spend) និងធាតុចេញ (output) ស្រដៀងនឹង Sprout។ "សកម្មភាព (action)" មួយមានទាំងប័ណ្ណ (note) តែមួយ (អាចជាប័ណ្ណសន្មត (dummy)) ដែលកំពុងចំណាយ និងប័ណ្ណតែមួយ (អាចជាប័ណ្ណសន្មត) ដែលកំពុងបង្កើត។

ប្រតិបត្តិការ (transaction) Orchard មួយមាន "បណ្តុំ (bundle)" សកម្មភាព និងភស្តុតាង Halo 2 តែមួយ ដែលគ្របដណ្តប់លើសកម្មភាពទាំងអស់ក្នុងបណ្តុំ។

- ការពិពណ៌នាសកម្មភាព៖ [8]
- សេចក្តីថ្លែងសៀគ្វី៖ [9]
- ហេតុផលនៃការរចនា៖ [25]

### ការប្តេជ្ញា (Commitments)

ពិធីការ Orchard មានគ្រោងការណ៍ប្តេជ្ញា (commitment scheme) សមមូលនឹង Sapling។ សម្រាប់ការប្តេជ្ញាដែលមិនមែនហូម៉ូម័រភីក (non-homomorphic) Orchard ប្រើ Sinsemilla ដែលមានប្រសិទ្ធភាពក្នុងបែប PLONK ជំនួសហាស Bowe–Hopwood Pedersen (Bowe–Hopwood Pedersen hash)។

- អនុគមន៍ហាស (hash function) Sinsemilla៖ [11]
- ការប្តេជ្ញា Sinsemilla៖ [14]
- ហេតុផលនៃការរចនា៖ [26]

### មែកធាងការប្តេជ្ញា (Commitment tree)

Orchard ប្រើរចនាសម្ព័ន្ធមែកធាងការប្តេជ្ញា (commitment tree) ដូចគ្នាបេះបិទនឹង Sapling លើកលែងតែយើងបង្កើតវាជាក់ស្តែង (instantiate) ដោយ Sinsemilla ជំនួសហាស Bowe–Hopwood Pedersen។

- ហេតុផលនៃការរចនា និងជម្រើសផ្សេងដែលបានពិចារណា៖ [27]

### សោ និងអាសយដ្ឋាន (Keys and addresses)

សោ និងអាសយដ្ឋានទូទាត់របស់ Orchard មានរចនាសម្ព័ន្ធស្រដៀងនឹង Sapling ដោយមានការផ្លាស់ប្តូរដូចតទៅ៖

- សោអនុញ្ញាតភស្តុតាង (proof authorizing key) ត្រូវបានដកចេញ ហើយឥឡូវនេះ `nk` គឺជាធាតុនៃកាយ (field element)។
- `ivk` ត្រូវបានគណនាជាការប្តេជ្ញា Sinsemilla ជំនួសធាតុចេញ BLAKE2s។ មានសមាសភាគ `rivk` បន្ថែមមួយនៃសោមើលពេញលេញ (full viewing key) ដែលដើរតួជាតម្លៃបង្កើតភាពចៃដន្យ (randomizer) សម្រាប់ការប្តេជ្ញានេះ។
- `ovk` ត្រូវបានបង្កើតបន្តពី `fvk` ជំនួសឱ្យការជាសមាសភាគនៃសោចំណាយ។
- ឥឡូវនេះ តម្លៃបំបែកអាសយដ្ឋាន (diversifier) ទាំងអស់ផ្តល់អាសយដ្ឋានទូទាត់ដែលមានសុពលភាព (valid)។

មិនមានការអ៊ិនកូដ (encoding) Bech32 ដែលបានកំណត់សម្រាប់អាសយដ្ឋានទូទាត់បាំង (shielded payment address) សោមើលចូល (incoming viewing key) ឬសោមើលពេញលេញ ដោយឡែករបស់ Orchard ទេ។ ជំនួសវិញ យើងកំណត់អាសយដ្ឋានទូទាត់រួម (unified payment address) និងសោមើលរួម (unified viewing key) ក្នុង [32]។ សោចំណាយ Orchard ត្រូវបានអ៊ិនកូដដោយប្រើ Bech32m តាមការបញ្ជាក់ក្នុង [20]។

<a id="part-specification-2"></a>

សោ Orchard អាចត្រូវបានបង្កើតបន្តពីសោដើមតាមរបៀបកំណត់ជាក់លាក់តាមឋានានុក្រម (hierarchical deterministic ឬ HD)។ យើងមិនយកយន្តការ HD របស់ Sapling ពី ZIP 32 មកសម្របសម្រាប់ Orchard ទេ។ ជំនួសវិញ យើងកំណត់យន្តការបង្កើតបន្តបែបរឹងមាំតែប៉ុណ្ណោះ (hardened-only derivation) (ស្រដៀងនឹង Sprout)។

- ដ្យាក្រាមសមាសភាគសោ៖ [6]
- លក្ខណៈបច្ចេកទេសសមាសភាគសោ៖ [10]
- ការអ៊ិនកូដ៖ [17] [18] [19] [20]
- លក្ខណៈបច្ចេកទេសនៃការបង្កើតសោបន្តពីសោដើមបែប HD៖ [29]
- ហេតុផលនៃការរចនា៖ [24]

### ប័ណ្ណ (Notes)

ប័ណ្ណ Orchard មានរចនាសម្ព័ន្ធ `(addr, v, ρ, φ, rcm)`។ `ρ` ត្រូវបានកំណត់ឱ្យស្មើនឹងតម្លៃមោឃកម្ម (nullifier) នៃប័ណ្ណដែលបានចំណាយក្នុងសកម្មភាពដដែលនោះ ដែលធានាថាវាមានតែមួយគត់មិនជាន់គ្នា។ `φ` និង `rcm` ត្រូវបានបង្កើតបន្តពីគ្រាប់ពូជ (seed) ចៃដន្យមួយ (ដូចក្នុង Sapling ក្រោយ ZIP 212 [30])។

- ប័ណ្ណ Orchard៖ [7]

### តម្លៃមោឃកម្ម (Nullifiers)

តម្លៃមោឃកម្មសម្រាប់ប័ណ្ណ Orchard ត្រូវបានគណនាដូចតទៅ៖

```text
nf = [F_nk(ρ) + φ (mod p)] 𝒢 + cm
```

ដែល `F` ត្រូវបានបង្កើតជាក់ស្តែងដោយ Poseidon ហើយ `𝒢` គឺជាគោលឯករាជ្យថេរ (fixed independent base)។

- Poseidon៖ [12]
- ហេតុផលនៃការរចនា និងជម្រើសផ្សេងដែលបានពិចារណា៖ [28]

### ហត្ថលេខា (Signatures)

Orchard ប្រើ RedPallas (RedDSA ដែលបង្កើតជាក់ស្តែងដោយខ្សែកោង Pallas) ជាគ្រោងការណ៍ហត្ថលេខា (signature scheme) របស់វា ជំនួស RedJubjub របស់ Sapling (RedDSA ដែលបង្កើតជាក់ស្តែងដោយខ្សែកោង Jubjub)។

- RedPallas៖ [13]

<a id="part-additional-rationale"></a>

## ហេតុផលបន្ថែម (Additional Rationale)

កត្តាជំរុញចម្បងក្នុងការស្នើពិធីការបាំង និងអាងបាំងថ្មី គឺតម្រូវការផ្ទេរសិទ្ធិអំណាចចំណាយ (spend authority) ទៅខ្សែកោងដែលអំណោយផលដល់ការហៅខ្លួនឯង។ សិទ្ធិអំណាចចំណាយក្នុងអាងបាំង Sapling មានឫសគល់លើខ្សែកោង Jubjub ប៉ុន្តែគេមិនស្គាល់វិធីណាមួយក្នុងការបង្កើតវដ្តខ្សែកោងដ៏មានប្រសិទ្ធភាព (ឬផ្លូវទៅកាន់វដ្តបែបនេះ) ពី Jubjub ឬ BLS12-381 ឡើយ។

ទោះបីភាពអំណោយផលដល់ការហៅខ្លួនឯងជាគោលដៅរចនាក៏ដោយ យើងមិនស្នើពិធីការដែលហៅខ្លួនឯងក្នុង ZIP នេះទេ។ ការដាក់ឱ្យដំណើរការដំណោះស្រាយពង្រីកទាំងមូលក្នុងការធ្វើឱ្យប្រសើរឡើង (upgrade) តែមួយ នឹងជាកិច្ចការប្រថុយប្រថាន ដែលមានផ្នែកជាច្រើនត្រូវដំណើរការជាមួយគ្នា។ ដោយផ្តោតតែលើសមាសភាគដែលអាចឱ្យមានពិធីការដែលហៅខ្លួនឯង (គឺវដ្តខ្សែកោង និងប្រព័ន្ធភស្តុតាង) យើងអាចចាប់ផ្តើមការផ្ទេរតម្លៃទៅពិធីការដែលអាចពង្រីកបាន មុនពេលដាក់ឱ្យដំណើរការពិធីការដែលអាចពង្រីកបាននោះផ្ទាល់។

ការផ្លាស់ប្តូរដែលនៅសល់ដែលយើងធ្វើធៀបនឹង Sapling មានហេតុផលជំរុញពីការធ្វើឱ្យពិធីការ Sapling សាមញ្ញជាងមុន (និងការកែតម្រូវចំណុចខ្វះខាត) និងការប្រើសមាសធាតុមូលដ្ឋានពិធីការ (protocol primitive) ដែលមានប្រសិទ្ធភាពជាងក្នុងការបំប្លែងជានព្វន្ត UltraPLONK។

<a id="part-security-and-privacy-considerations"></a>

## ការពិចារណាអំពីសុវត្ថិភាព និងឯកជនភាព (Security and Privacy Considerations)

ZIP នេះកំណត់អាងបាំងថ្មីមួយ។ ដូច Sapling ដែរ ពិធីការ Orchard គាំទ្រតែការចំណាយប័ណ្ណ Orchard ប៉ុណ្ណោះ ហើយការផ្លាស់ទី ZEC ចូល ឬចេញពីអាង Orchard កើតឡើងតាមរយៈវាលប្រតិបត្តិការ (transaction field) `valueBalanceOrchard`។ ការនេះមានចំណុចដែលត្រូវពិចារណាដូចតទៅ៖

- អាង Orchard បង្កើតសំណុំអនាមិក (anonymity set) ដាច់ដោយឡែកពីអាង Sprout និង Sapling។ អាងថ្មីនឹងចាប់ផ្តើមដោយមានប័ណ្ណសូន្យ (ដូច Sapling នៅពេលដាក់ឱ្យដំណើរការ) ប៉ុន្តែប្រតិបត្តិការក្នុង Orchard នឹងបង្កើនទំហំនៃសំណុំអនាមិកលឿនជាង Sapling ដោយសារលក្ខណៈលាក់ចំនួនធាតុ (arity-hiding) នៃសកម្មភាព Orchard។
- "ច្រករបាំងបង្វិលតម្លាភាព (transparent turnstile)" ដែលបង្កើតដោយវាល `valueBalanceOrchard` រួមជាមួយការពិនិត្យការឯកភាពគ្នា (consensus check) ថាសមតុល្យរបស់អាងនីមួយៗមិនអាចអវិជ្ជមាន ធានារួមគ្នាថា កំហុសក្លែងបន្លំប្រាក់ណាមួយដែលអាចមានក្នុងពិធីការ ឬការអនុវត្ត Orchard ត្រូវបានទប់ឱ្យនៅត្រឹមក្នុងអាង Orchard ហើយដូចគ្នានេះដែរ កំហុសក្លែងបន្លំប្រាក់ណាមួយដែលអាចមានក្នុងអាងបាំងដែលមានស្រាប់ មិនអាចបង្កអតិផរណា (inflation) ក្នុងអាង Orchard បានទេ។
- ការចំណាយប្រាក់ដែលស្ថិតក្នុងអាង Orchard ទៅអាសយដ្ឋានដែលមិនមែន Orchard នឹងបង្ហាញតម្លៃនៃប្រតិបត្តិការ។ នេះជាផលរំខានចាំបាច់នៃច្រករបាំងបង្វិលតម្លាភាព ប៉ុន្តែអាចកាត់បន្ថយបាន ដោយផ្ទេរសកម្មភាពបាំងភាគច្រើនទៅអាង Orchard ហើយធ្វើឱ្យប្រតិបត្តិការទាំងនេះក្លាយជាភាគតិច។ កាបូប (wallet) គួរ (SHOULD) បង្ហាញក្នុងបទពិសោធន៍អ្នកប្រើប្រាស់ (UX) នៃការបង្កើតប្រតិបត្តិការរបស់វា ថាចំនួនទឹកប្រាក់ត្រូវបានបង្ហាញក្នុងស្ថានភាពទាំងនេះ។

  - កាបូប គួរ (SHOULD) ចាត់វិធានការផ្ទេរមូលដ្ឋានអ្នកប្រើប្រាស់របស់ខ្លួន ឱ្យរក្សាទុកប្រាក់ដូចៗគ្នាក្នុងអាង Orchard។ ការអនុវត្តល្អបំផុតសម្រាប់ការគ្រប់គ្រងអាងច្រើនដោយកាបូប នឹងត្រូវបានរៀបរាប់ក្នុង ZIP មួយនៅពេលក្រោយ។ [31]

<a id="part-test-vectors"></a>

## វ៉ិចទ័រសាកល្បង (Test Vectors)

- [https://github.com/zcash-hackworks/zcash-test-vectors/pull/14](https://github.com/zcash-hackworks/zcash-test-vectors/pull/14)

<a id="part-reference-implementation"></a>

## ការអនុវត្តយោង (Reference Implementation)

- [https://github.com/zcash/halo2](https://github.com/zcash/halo2)
- [https://github.com/zcash/orchard](https://github.com/zcash/orchard)

<a id="part-deployment"></a>

## ការដាក់ឱ្យដំណើរការ (Deployment)

ZIP នេះត្រូវបានស្នើឱ្យចាប់ផ្តើមមានប្រសិទ្ធភាពជាមួយការធ្វើឱ្យបណ្តាញប្រសើរឡើង 5 (Network Upgrade 5)។

<a id="part-references"></a>

## ឯកសារយោង (References)

[1] Information on BCP 14 — "RFC 2119: Key words for use in RFCs to Indicate Requirement Levels" and "RFC 8174: Ambiguity of Uppercase vs Lowercase in RFC 2119 Key Words"\
[https://www.rfc-editor.org/info/bcp14](https://www.rfc-editor.org/info/bcp14)

[2] Parameter Generation\
[https://z.cash/technology/paramgen/](https://z.cash/technology/paramgen/)

[3] Zcash Counterfeiting Vulnerability Successfully Remediated\
[https://electriccoin.co/blog/zcash-counterfeiting-vulnerability-successfully-remediated/](https://electriccoin.co/blog/zcash-counterfeiting-vulnerability-successfully-remediated/)

[4] Zcash Protocol Specification, Version 2021.2.16 or later [NU5 proposal]\
[https://zips.z.cash/protocol/protocol.pdf](https://zips.z.cash/protocol/protocol.pdf)

[5] Zcash Protocol Specification, Version 2021.2.16 [NU5 proposal]. Section 3.12: Mainnet and Testnet\
[https://zips.z.cash/protocol/protocol.pdf#networks](https://zips.z.cash/protocol/protocol.pdf#networks)

[6] Zcash Protocol Specification, Version 2021.2.16 [NU5 proposal]. Section 3.1: Payment Addresses and Keys\
[https://zips.z.cash/protocol/protocol.pdf#addressesandkeys](https://zips.z.cash/protocol/protocol.pdf#addressesandkeys)

[7] Zcash Protocol Specification, Version 2021.2.16 [NU5 proposal]. Section 3.2: Notes\
[https://zips.z.cash/protocol/protocol.pdf#notes](https://zips.z.cash/protocol/protocol.pdf#notes)

[8] Zcash Protocol Specification, Version 2021.2.16 [NU5 proposal]. Section 3.7: Action Transfers and their Descriptions\
[https://zips.z.cash/protocol/protocol.pdf#actions](https://zips.z.cash/protocol/protocol.pdf#actions)

[9] Zcash Protocol Specification, Version 2021.2.16 [NU5 proposal]. Section 4.17.4: Action Statement (Orchard)\
[https://zips.z.cash/protocol/protocol.pdf#actionstatement](https://zips.z.cash/protocol/protocol.pdf#actionstatement)

[10] Zcash Protocol Specification, Version 2021.2.16 [NU5 proposal]. Section 4.2.3: Orchard Key Components\
[https://zips.z.cash/protocol/protocol.pdf#orchardkeycomponents](https://zips.z.cash/protocol/protocol.pdf#orchardkeycomponents)

[11] Zcash Protocol Specification, Version 2021.2.16 [NU5 proposal]. Section 5.4.1.9: Sinsemilla Hash Function\
[https://zips.z.cash/protocol/protocol.pdf#concretesinsemillahash](https://zips.z.cash/protocol/protocol.pdf#concretesinsemillahash)

[12] Zcash Protocol Specification, Version 2021.2.16 [NU5 proposal]. Section 5.4.1.10: PoseidonHash Function\
[https://zips.z.cash/protocol/protocol.pdf#poseidonhash](https://zips.z.cash/protocol/protocol.pdf#poseidonhash)

[13] Zcash Protocol Specification, Version 2021.2.16 [NU5 proposal]. Section 5.4.7: RedDSA, RedJubjub, and RedPallas\
[https://zips.z.cash/protocol/protocol.pdf#concretereddsa](https://zips.z.cash/protocol/protocol.pdf#concretereddsa)

[14] Zcash Protocol Specification, Version 2021.2.16 [NU5 proposal]. Section 5.4.8.4: Sinsemilla commitments\
[https://zips.z.cash/protocol/protocol.pdf#concretesinsemillacommit](https://zips.z.cash/protocol/protocol.pdf#concretesinsemillacommit)

[15] Zcash Protocol Specification, Version 2021.2.16 [NU5 proposal]. Section 5.4.9.6: Pallas and Vesta\
[https://zips.z.cash/protocol/protocol.pdf#pallasandvesta](https://zips.z.cash/protocol/protocol.pdf#pallasandvesta)

[16] Zcash Protocol Specification, Version 2021.2.16 [NU5 proposal]. Section 5.4.9.8: Group Hash into Pallas and Vesta\
[https://zips.z.cash/protocol/protocol.pdf#concretegrouphashpallasandvesta](https://zips.z.cash/protocol/protocol.pdf#concretegrouphashpallasandvesta)

<a id="part-references-2"></a>

[17] Zcash Protocol Specification, Version 2021.2.16 [NU5 proposal]. Section 5.6.4.2: Orchard Raw Payment Addresses\
[https://zips.z.cash/protocol/protocol.pdf#orchardpaymentaddrencoding](https://zips.z.cash/protocol/protocol.pdf#orchardpaymentaddrencoding)

[18] Zcash Protocol Specification, Version 2021.2.16 [NU5 proposal]. Section 5.6.4.3: Orchard Raw Incoming Viewing Keys\
[https://zips.z.cash/protocol/protocol.pdf#orchardinviewingkeyencoding](https://zips.z.cash/protocol/protocol.pdf#orchardinviewingkeyencoding)

[19] Zcash Protocol Specification, Version 2021.2.16 [NU5 proposal]. Section 5.6.4.4: Orchard Raw Full Viewing Keys\
[https://zips.z.cash/protocol/protocol.pdf#orchardfullviewingkeyencoding](https://zips.z.cash/protocol/protocol.pdf#orchardfullviewingkeyencoding)

[20] Zcash Protocol Specification, Version 2021.2.16 [NU5 proposal]. Section 5.6.4.5: Orchard Spending Keys\
[https://zips.z.cash/protocol/protocol.pdf#orchardspendingkeyencoding](https://zips.z.cash/protocol/protocol.pdf#orchardspendingkeyencoding)

[21] Zcash Protocol Specification, Version 2021.2.16. Section 8: Differences from the Zerocash paper\
[https://zips.z.cash/protocol/protocol.pdf#differences](https://zips.z.cash/protocol/protocol.pdf#differences)

[22] The halo2 Book: 1.2 PLONKish Arithmetization\
[https://zcash.github.io/halo2/concepts/arithmetization.html](https://zcash.github.io/halo2/concepts/arithmetization.html)

[23] The halo2 Book: 3.1. Proving system\
[https://zcash.github.io/halo2/design/proving-system.html](https://zcash.github.io/halo2/design/proving-system.html)

[24] The Orchard Book: 3.1. Keys and addresses\
[https://zcash.github.io/orchard/design/keys.html](https://zcash.github.io/orchard/design/keys.html)

[25] The Orchard Book: 3.2. Actions\
[https://zcash.github.io/orchard/design/actions.html](https://zcash.github.io/orchard/design/actions.html)

[26] The Orchard Book: 3.3. Commitments\
[https://zcash.github.io/orchard/design/commitments.html](https://zcash.github.io/orchard/design/commitments.html)

[27] The Orchard Book: 3.4. Commitment tree\
[https://zcash.github.io/orchard/design/commitment-tree.html](https://zcash.github.io/orchard/design/commitment-tree.html)

[28] The Orchard Book: 3.5. Nullifiers\
[https://zcash.github.io/orchard/design/nullifiers.html](https://zcash.github.io/orchard/design/nullifiers.html)

[29] ZIP 32: Shielded Hierarchical Deterministic Wallets\
[https://zips.z.cash/zip-0032](https://zips.z.cash/zip-0032)

[30] ZIP 212: Allow Recipient to Derive Sapling Ephemeral Secret from Note Plaintext\
[https://zips.z.cash/zip-0212](https://zips.z.cash/zip-0212)

[31] ZIP 315: Best Practices for Wallet Handling of Multiple Pools\
[https://zips.z.cash/zip-0315](https://zips.z.cash/zip-0315)

[32] ZIP 316: Unified Addresses and Unified Viewing Keys\
[https://zips.z.cash/zip-0316](https://zips.z.cash/zip-0316)

[33] draft-irtf-cfrg-hash-to-curve-10: Hashing to Elliptic Curves\
[https://www.ietf.org/archive/id/draft-irtf-cfrg-hash-to-curve-10.html](https://www.ietf.org/archive/id/draft-irtf-cfrg-hash-to-curve-10.html)

[34] Pallas/Vesta supporting evidence\
[https://github.com/zcash/pasta](https://github.com/zcash/pasta)

<a id="source-reference"></a>

## ឯកសារយោងដើម (Original Reference)

Daira-Emma Hopwood, Jack Grigg, Sean Bowe, Kris Nuttycombe, Ying Tong Lai (Zcash Improvement Proposals), "ZIP 224: Orchard Shielded Protocol," [https://zips.z.cash/zip-0224](https://zips.z.cash/zip-0224), accessed 2026-12-27.
