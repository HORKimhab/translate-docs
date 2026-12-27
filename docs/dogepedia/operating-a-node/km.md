> ការបកប្រែនេះមិនមែនជាការបកប្រែផ្លូវការទេ។ បើមានចំណុចខុសគ្នា សូមយកឯកសារដើមជាគោល។
>
> ឯកសារដើម៖ [Operate a Dogecoin Node](https://dogecoin.com/dogepedia/how-tos/operating-a-node/) ដោយ The Dogecoin Foundation។ អាជ្ញាប័ណ្ណ៖ MIT, Copyright (c) 2021 The Dogecoin Foundation។ កាលបរិច្ឆេទបកប្រែ៖ 2026-12-26។

<a id="part-text"></a>

# ដំណើរការថ្នាំង Dogecoin (Operate a Dogecoin Node)

បណ្តាញ Dogecoin គឺជាបណ្តាញទូទាត់ពីបុគ្គលទៅបុគ្គល (peer-to-peer) ដែលមានកុំព្យូទ័ររាប់ពាន់គ្រឿង ហៅថា[**ថ្នាំង** (nodes)](https://dogecoin.com/dogepedia/articles/what-is-a-node/)។ ថ្នាំងនីមួយៗនេះកំពុងដំណើរការកម្មវិធី (software) ឯកទេស។ **Dogecoin Core** ដែលជា*ការអនុវត្តយោង* (reference implementation) របស់ Dogecoin គឺជាកម្មវិធីដែលគេប្រើជាទូទៅជាង ដើម្បីដំណើរការថ្នាំង Dogecoin។ អ្នកអាចទាញយកវាពីគេហទំព័រផ្លូវការ [**Dogecoin.com**](https://dogecoin.com/) និងដោយផ្ទាល់ពី[**ឃ្លាំងកូដ Github** (Github repository)](https://github.com/dogecoin/dogecoin/releases)។

ការដំណើរការ[**ថ្នាំងពេញ** (full node)](https://dogecoin.com/dogepedia/articles/what-is-a-node/#full-nodes) គឺជាសេវាដែលអ្នកស្ម័គ្រចិត្តក្នុងបណ្តាញ ហៅថា *ប្រតិបត្តិករថ្នាំង* (node operators) ផ្តល់ដល់សហគមន៍ Dogecoin។ ខុសពីអ្វីដែលកើតឡើងពេលជីករ៉ែ (mining) ការដំណើរការថ្នាំងមិននាំឱ្យមានការលើកទឹកចិត្ត (incentive) ឬរង្វាន់ដោយផ្ទាល់ទេ ប៉ុន្តែវាធ្វើឱ្យបណ្តាញ Dogecoin កាន់តែធន់ ដូច្នេះរួមចំណែកដល់អត្ថប្រយោជន៍ប្រើប្រាស់ (utility) និងការទទួលយក (adoption)។

ថ្នាំងពេញដែលដំណើរការលើម៉ាស៊ីនដែលមានទំហំថាស (disk space) និងកម្រិតបញ្ជូនទិន្នន័យ (bandwidth) គ្រប់គ្រាន់ នឹងជួយ៖

- ការពារប្រឆាំងនឹងការត្រួតពិនិត្យរារាំង (censorship)
- ការពារប្រឆាំងនឹងការវាយប្រហារបដិសេធសេវា (denial of service, DoS) លើបណ្តាញ
- ផ្តល់លទ្ធភាពបម្រុង (redundancy) ដល់បណ្តាញ ដោយផ្តល់កម្រិតបញ្ជូនទិន្នន័យបន្ថែម ដែលអាចសំខាន់បំផុត ពេលសកម្មភាពកើនឡើងភ្លាមៗ
- [បង្កើតមូលដ្ឋានសម្រាប់កម្រៃ និងដែនកំណត់ចំនួនល្អិត តាមការកំណត់គោលការណ៍បញ្ជូនបន្ត (Establish a baseline for fees and dust limits through setting relay policies)](#part-advanced-configuration) (ចាប់ពី Dogecoin Core v1.14.4)

អ្នកអាចអានបន្ថែមអំពីខ្សែសង្វាក់ប្លុក (blockchain) និងថ្នាំង Dogecoin ក្នុងអត្ថបទ Dogepedia ទាំងនេះ៖

- [**តើខ្សែសង្វាក់ប្លុកជាអ្វី?** (What is a blockchain?)](https://dogecoin.com/dogepedia/articles/what-is-a-blockchain/)
- [**តើថ្នាំងជាអ្វី?** (What is a node?)](https://dogecoin.com/dogepedia/articles/what-is-a-node/)

ចាប់តាំងពី Dogecoin Core 1.14.4 សហគមន៍បានខិតខំយ៉ាងខ្លាំង ដើម្បីផ្តល់ឯកសារណែនាំ (documentation) ទាន់សម័យជាងមុនសម្រាប់ប្រតិបត្តិករថ្នាំង។ ឯកសារណែនាំនេះ ដែលក៏មានប្រយោជន៍សម្រាប់អ្នកប្រើប្រាស់កម្រិតខ្ពស់ និងអ្នកដែលមានគម្រោងបង្កើតកញ្ចប់ (package) សម្រាប់ប្រព័ន្ធប្រតិបត្តិការ (operating system) ជាក់លាក់របស់ខ្លួន មានបញ្ចូលក្នុងឃ្លាំងកូដ Dogecoin Core លើ Github។ អ្នកក៏អាចអានវាលើអ៊ីនធឺណិត [នៅទីនេះ](https://github.com/dogecoin/dogecoin/tree/master/doc)។

<a id="part-summary"></a>

## សង្ខេប (Summary)

- [តម្រូវការអប្បបរមា (Minimum Requirements)](#part-minimum-requirements)
- [ថតទិន្នន័យ (Data Directory)](#part-data-directory)
- [សេចក្តីប្រកាសបដិសេធ៖ សុវត្ថិភាព (Disclaimer: Security)](#part-disclaimer-security)
- [ការដាក់ឱ្យដំណើរការថ្នាំង (Deploying a Node)](#part-deploying-a-node)
    - [ការបង្កើតពីកូដប្រភព (Building from Source)](#part-deploying-a-node)
    - [Windows](#part-deploying-a-node)
    - [macOS](#part-deploying-a-node-3)
    - [Linux](#part-deploying-a-node-3)
- [ការដំឡើងកំណែ Dogecoin Core (Upgrading Dogecoin Core)](#part-upgrading-dogecoin-core)
- [ការកំណត់រចនាសម្ព័ន្ធបណ្តាញ (Network Configuration)](#part-network-configuration)
- [ការកំណត់រចនាសម្ព័ន្ធកម្រិតខ្ពស់ (Advanced Configuration)](#part-advanced-configuration)
- [Dogecoin CLI](#part-dogecoin-cli)
- [ជំនួយ និងការគាំទ្រ (Help & Support)](#part-finding-help-as-a-dogecoin-node-operator)

***

<a id="part-minimum-requirements"></a>

## តម្រូវការអប្បបរមា (Minimum Requirements)

ការដំណើរការថ្នាំងមិនស្មុគស្មាញដូចការជីករ៉ែ Dogecoin ទេ ព្រោះវាមិនត្រូវការឧបករណ៍រឹង (hardware) ឯកទេស ហើយមិនប្រើអគ្គិសនីច្រើនជិតស្មើនោះឡើយ។ តាមពិត បើអ្នកមានកុំព្យូទ័រដែលបើក ២៤/២៤ រួចហើយ និងការតភ្ជាប់អ៊ីនធឺណិតគ្មានកំណត់ទិន្នន័យ (unmetered) ការដំណើរការថ្នាំងអាចធ្វើនៅផ្ទៃខាងក្រោយ (background)។ តម្រូវការសម្រាប់ដំណើរការថ្នាំងគឺ៖

- បច្ចុប្បន្ន ទំហំថាស HD យ៉ាងតិច ៦០GB បើអាចនៅលើថាសលឿន ដើម្បីរក្សាទុកច្បាប់ចម្លងពេញលេញនៃខ្សែសង្វាក់ប្លុក។ អ្នកនឹងត្រូវការទំហំថាសបន្ថែម ពេលខ្សែសង្វាក់ប្លុករីកធំ ដូច្នេះការចាប់ផ្តើមជាមួយថាសធំជាង គឺជាគំនិតល្អ។
- អង្គចងចាំ (RAM) ២GB។
- ការតភ្ជាប់អ៊ីនធឺណិតគ្មានកំណត់ទិន្នន័យ ឬយ៉ាងហោចណាស់ការតភ្ជាប់អ៊ីនធឺណិតដែលអនុញ្ញាតចរាចរណ៍ចេញ (outbound traffic) យ៉ាងច្រើន។ ក្នុងមួយខែជាមធ្យម ថ្នាំងដែលពេញនិយមអាចប្រើការផ្ទេរទិន្នន័យរហូតដល់ ១TB។ ចំនួននេះកើនឡើងយ៉ាងច្រើន ក្នុងអំឡុងពេលដែលបណ្តាញមានសកម្មភាពខ្ពស់។
- គេណែនាំអង្គដំណើរការកណ្តាល (CPU) ពហុស្នូល (multi-core) បើអ្នកមានគម្រោងធ្វើការ/ប្រើកុំព្យូទ័រ ពេលថ្នាំងកំពុងដំណើរការ។
- បើអ្នកចង់ផ្តល់សេវាដ៏មានតម្លៃដល់បណ្តាញ សំខាន់ដែលថ្នាំងអាចនៅលើបណ្តាញ (online) បានរយៈពេលយូរ។ តាមឧត្តមគតិ ថ្នាំងគួរដំណើរការជាបន្តបន្ទាប់ ២៤/២៤។

ប្រតិបត្តិករថ្នាំងជាច្រើនប្រើសេវា VPS សម្រាប់ដាក់ថ្នាំង Dogecoin របស់ខ្លួន។ បើមានទំហំថាស HD គ្រប់គ្រាន់ CPU ពហុស្នូលទំនើប និងការផ្ទេរទិន្នន័យចេញគ្រប់គ្រាន់ គេអាចដាក់គេហទំព័រមួយ លើម៉ាស៊ីនមេ (server) តែមួយជាមួយថ្នាំងដែលកំពុងដំណើរការ។

***

<a id="part-data-directory"></a>

## ថតទិន្នន័យ (Data Directory)

ថតទិន្នន័យ (data directory) គឺជាទីតាំងដែលរក្សាទុកឯកសារខ្សែសង្វាក់ប្លុក រួមជាមួយឯកសារកំណត់ហេតុ (log) និងឯកសារកាបូប (wallet)។ អ្នកគួរប្រាកដថា ថតនេះស្ថិតនៅលើថាសដែលមានទំហំគ្រប់គ្រាន់។ ទីតាំងនៃថតនេះអាចផ្លាស់ប្តូរបាន ដោយប្រើអាគុយម៉ង់ (argument) -datadir= ពេលចាប់ផ្តើមថ្នាំង Dogecoin របស់អ្នក ឬប្រើការកំណត់ដូចគ្នាក្នុង[ឯកសារ dogecoin.conf (dogecoin.conf file)](#part-advanced-configuration)។

នេះជាទីតាំងលំនាំដើមនៃថតទិន្នន័យ Dogecoin Core៖

វេទិកា | ទីតាំងថតទិន្នន័យ
---------|--------------------
Linux    | `$HOME/.dogecoin`
macOS    | `$HOME/Library/Application Support/Dogecoin`
Windows  | `%APPDATA%\Dogecoin`

***

<a id="part-disclaimer-security"></a>

## សេចក្តីប្រកាសបដិសេធ៖ សុវត្ថិភាព (Disclaimer: Security)

មគ្គុទ្ទេសក៍នេះផ្តោតលើការផ្តល់សេចក្តីណែនាំ សម្រាប់ដំណើរការថ្នាំង ដើម្បីគាំទ្របណ្តាញ Dogecoin។

ការដំណើរការថ្នាំងពេញក៏អាចមានប្រយោជន៍សម្រាប់អាជីវកម្ម ឬអ្នកផ្តល់សេវាដែរ។ ក្នុងករណីទាំងនេះ អាចត្រូវការការប្រុងប្រយ័ត្នបន្ថែម ទាក់ទងនឹងសុវត្ថិភាពនៃម៉ាស៊ីនដែលថ្នាំងកំពុងដំណើរការ។ រឿងនេះមិនមានក្នុងអត្ថបទនេះទេ ហើយអាចត្រូវការអ្នកគ្រប់គ្រងប្រព័ន្ធ (system administrator) ដែលមានបទពិសោធន៍។

ជាទូទៅ ការដំណើរការថ្នាំងមិនខុសពីធម្មជាតិ ឬមានសុវត្ថិភាពតិចជាង ការដំណើរការសេវាពីបុគ្គលទៅបុគ្គលផ្សេងទៀតលើកុំព្យូទ័ររបស់អ្នកទេ ដរាបណាអ្នករក្សាកម្មវិធី Dogecoin Core របស់អ្នកឱ្យទាន់សម័យ។ ប៉ុន្តែ ថ្នាំងគឺជាសេវាសាធារណៈ៖ លើកលែងតែអ្នកដំណើរការវានៅពីក្រោយប្រព័ន្ធប្រូកស៊ី (proxy) ណាមួយ អាសយដ្ឋានពិធីការអ៊ីនធឺណិត (IP) របស់អ្នក ហើយដូច្នេះទីតាំងរបស់អ្នក នឹងត្រូវបានផ្សាយទៅពិភពខាងក្រៅ។ ដោយហេតុនេះ ជាញឹកញាប់គេណែនាំ**កុំ**ឱ្យប្រើថ្នាំងសម្រាប់កាន់ Dogecoin ចំនួនច្រើន (តាមពិត Dogecoin Core ក៏អាចប្រើជាកម្មវិធីកាបូប (wallet application) បានដែរ)។ សម្រាប់ការនោះ គេណែនាំឱ្យអ្នកពឹងផ្អែកលើដំណោះស្រាយកាបូបត្រជាក់ (cold wallet) ដូចជា[*កាបូបឧបករណ៍រឹង* (hardware wallet)](https://dogecoin.com/dogepedia/articles/dogecoin-hardware-wallets/)។

***

<a id="part-deploying-a-node"></a>

## ការដាក់ឱ្យដំណើរការថ្នាំង (Deploying a Node)

ការដំឡើងថ្នាំងគឺងាយស្រួលបំផុត។ ជាមូលដ្ឋាន វាដូចជាការដំឡើងកម្មវិធីផ្សេងទៀតណាមួយដែរ ឱ្យតែម៉ាស៊ីនរបស់អ្នកបំពេញតម្រូវការដែលបានរាយខាងលើ។

នេះជាដំណើរការសម្រាប់គ្រប់វេទិកា៖

- ទាញយក Dogecoin Core ពី[**គេហទំព័រ Dogecoin.com** (Dogecoin.com website)](https://dogecoin.com/) ផ្លូវការ ឬពី[**ឃ្លាំងកូដ Github របស់ Dogecoin** (Dogecoin Github repository)](https://github.com/dogecoin/dogecoin/releases)។ ជ្រើសរើសកំណែសម្រាប់ប្រព័ន្ធប្រតិបត្តិការជាក់លាក់របស់អ្នក។ នៅពេលសរសេរអត្ថបទនេះ ឃ្លាំងកូដ Github រួមមានកំណែដែលបានបង្កើតរួច (build) សម្រាប់ម៉ាស៊ីន Windows, macOS និង Linux។ មានកំណែឯកទេសផ្សេងទៀត ដែលអ្នករួមចំណែក Dogecoin ថែទាំ។
- ដំឡើង Dogecoin Core ដូចដែលអ្នកដំឡើងកម្មវិធីផ្សេងទៀតណាមួយ។
- ចាប់ផ្តើម Dogecoin Core (កំណែដេម៉ុន (daemon) ឬចំណុចប្រទាក់ក្រាហ្វិកសម្រាប់អ្នកប្រើប្រាស់ (GUI))។
- រង់ចាំឱ្យ Dogecoin Core ធ្វើសមកាលកម្ម (sync) ជាមួយបណ្តាញ៖ លើកដំបូងដែលអ្នកចាប់ផ្តើម Dogecoin Core ការនេះអាចចំណាយពេលលើសពី ២៤ ម៉ោង អាស្រ័យលើស្ថានភាពបណ្តាញ និងការតភ្ជាប់អ៊ីនធឺណិតរបស់អ្នក។ សូមអត់ធ្មត់!
- ក្នុងករណីភាគច្រើន អ្នកអាចត្រូវបើកច្រក (port) 22556 ក្នុងរ៉ោតទ័រ/ជញ្ជាំងការពារ (router/firewall) របស់អ្នក ដើម្បីអនុញ្ញាតការតភ្ជាប់ចូល (incoming connection)។

### ការបង្កើត Dogecoin Core ពីកូដប្រភព (Building Dogecoin Core From Source)

សហគមន៍ផ្តល់កញ្ចប់ដែលបានបង្កើតរួច សម្រាប់ប្រព័ន្ធប្រតិបត្តិការ និងការចែកចាយ (distribution) ពេញនិយមបំផុត ហើយកញ្ចប់ថ្មីៗត្រូវបានបន្ថែមជាទៀងទាត់។ ទោះយ៉ាងណា ឯកសារណែនាំផ្លូវការដែលមកជាមួយ Dogecoin Core រួមមានសេចក្តីណែនាំអំពីការបង្កើត សម្រាប់ប្រព័ន្ធប្រតិបត្តិការមួយចំនួន រួមទាំងការចែកចាយ Linux មួយចំនួន ដែលមានប្រយោជន៍សម្រាប់អ្នកប្រើប្រាស់ទាំងអស់ ដែលត្រូវការ ឬចង់បង្កើត Dogecoin Core ពីកូដប្រភព (source)។

សេចក្តីណែនាំអំពីការបង្កើត អាចរកបាន[នៅទីនេះ](https://github.com/dogecoin/dogecoin/tree/master/doc)។

### សេចក្តីណែនាំសម្រាប់ Windows (Windows Instructions)

- ក្រោយពេលអ្នកបានទាញយក Dogecoin Core កំណែសម្រាប់ Windows សូមទៅថត Downloads របស់អ្នក ហើយដំណើរការកម្មវិធីដំឡើង ដោយចុចពីរដងលើរូបតំណាង។
- Windows នឹងសុំឱ្យអ្នកបញ្ជាក់។ ចុច Yes។
- អ្នកអាចទទួលបានការព្រមានពីកម្មវិធីកម្ចាត់មេរោគ (antivirus) របស់អ្នក ទាក់ទងនឹងកម្មវិធីព្យាបាទ (malware) ដែលមានក្នុង Dogecoin Core។ ដរាបណាអ្នកបានទាញយកវាពីគេហទំព័រផ្លូវការ Dogecoin.com ឬពីឃ្លាំងកូដ Github គ្មានហានិភ័យក្នុងការដំឡើង Dogecoin Core ទេ។ ការព្រមាននោះជាការរកឃើញខុស (false positive)។ បន្ថែម Dogecoin Core ទៅក្នុងបញ្ជីអនុញ្ញាត (whitelist) ក្នុងផ្ទាំងបញ្ជារបស់កម្មវិធីកម្ចាត់មេរោគ រួចសាកល្បងដំឡើងវាម្តងទៀត។
- ក្រោយពេលដំឡើង Dogecoin Core គួរមាននៅក្នុងម៉ឺនុយ Start របស់អ្នក។ ចុចលើរូបតំណាង ហើយ Dogecoin Core នឹងបើក។
- បើអ្វីៗដំណើរការល្អ Dogecoin Core នឹងចាប់ផ្តើមទាញយកច្បាប់ចម្លងនៃខ្សែសង្វាក់ប្លុក។ ការនេះអាចចំណាយពេលលើសពី ២៤ ម៉ោង ហើយក្នុងករណីខ្លះ រាប់ថ្ងៃ។
- ដើម្បីគាំទ្របណ្តាញ Dogecoin អ្នកត្រូវអនុញ្ញាតការតភ្ជាប់ចូល ដោយបើកច្រក 22556 ក្នុងជញ្ជាំងការពារ និងរ៉ោតទ័ររបស់អ្នក។ សូមទៅផ្នែក[**ការកំណត់រចនាសម្ព័ន្ធបណ្តាញ** (Network Configuration)](#part-network-configuration) សម្រាប់សេចក្តីណែនាំអំពីរបៀបធ្វើ។

<a id="part-deploying-a-node-2"></a>

ក្រោយពេលការទាញយកខ្សែសង្វាក់ប្លុកដំបូងបានបញ្ចប់ ហើយអ្នកបានបើកការតភ្ជាប់ចូល Dogecoin Core រួចរាល់សម្រាប់ដំណើរការជាថ្នាំងពេញក្នុងបណ្តាញ។ ទោះយ៉ាងណា អ្នកអាចនៅតែចង់ផ្លាស់ប្តូរការកំណត់ពីរបី។

- ត្រូវប្រាកដថាការតភ្ជាប់ចូលត្រូវបានបើកក្នុង Dogecoin Core របស់អ្នក។ ទៅ Settings -> Options។ ក្នុងផ្ទាំង Network ជម្រើស "Allow Incoming Connections" ត្រូវតែបានគូសធីក។

    ![ការដំឡើង Dogecoin Core លើ Windows៖ ជម្រើសបណ្តាញ](images/windows-network-options.png)
- បើអ្នកចង់ឱ្យ Dogecoin Core ចាប់ផ្តើមដោយស្វ័យប្រវត្តិ ពេលអ្នកបើកម៉ាស៊ីន សូមទៅ Settings -> Options។ ក្នុងផ្ទាំង Main បើកជម្រើស "Start Dogecoin Core on system login"។

    ![ការដំឡើង Dogecoin Core លើ Windows៖ ចាប់ផ្តើមពេលចូលប្រព័ន្ធ](images/windows-enable-startup.png)
- បើអ្នកចង់ផ្លាស់ប្តូរភាសានៃចំណុចប្រទាក់ សូមទៅ Settings -> Options។ ក្នុងផ្ទាំង Display អ្នកនឹងអាចប្តូរទៅភាសាមួយ ក្នុងចំណោមភាសាដែល Dogecoin Core គាំទ្របច្ចុប្បន្ន។

    ![ការដំឡើង Dogecoin Core លើ Windows៖ ផ្លាស់ប្តូរភាសា](images/windows-display-options.png)

ការកំណត់រចនាសម្ព័ន្ធបន្ថែម អាចរកបានក្នុងផ្នែក[**ការកំណត់រចនាសម្ព័ន្ធកម្រិតខ្ពស់** (Advanced Configuration)](#part-advanced-configuration)។

#### Dogecoin CLI លើ Windows (Dogecoin CLI on Windows)

អ្នកអភិវឌ្ឍន៍ (developer) និងនរណាក៏ដោយដែលមិនត្រូវការប្រើ Dogecoin កំណែ GUI (ចំណុចប្រទាក់ក្រាហ្វិកសម្រាប់អ្នកប្រើប្រាស់ (Graphical User Interface)) អាចប្រើដេម៉ុន Dogecoin Core ជំនួសវិញ។

- បើកម៉ឺនុយ Start រួចវាយ "cmd" ហើយចុចលើរូបតំណាង Command Prompt។
- ក្នុងបង្អួច Command Prompt សូមវាយពាក្យបញ្ជាខាងក្រោម ដើម្បីចាប់ផ្តើមដេម៉ុន៖

    ```console
    C:\Users\shibetoshi> cd "C:\Program Files\Dogecoin\daemon\"
    C:\Program Files\Dogecoin\daemon> dogecoind -daemon    
    ```

    អ្នកនឹងត្រូវកែទីតាំង (path) បើអ្នកមិនបានដំឡើង Dogecoin ក្នុងទីតាំងដំឡើងលំនាំដើម។
- ដេម៉ុន Dogecoin Core ឥឡូវកំពុងចាប់ផ្តើម។ អ្នកឥឡូវអាចចូលប្រើចំណុចប្រទាក់ JSON-RPC របស់ Dogecoin Core ដោយប្រើ Dogecoin CLI (ចំណុចប្រទាក់បន្ទាត់ពាក្យបញ្ជា (Command Line Interface)) ដែលក្នុងការដំឡើង Windows លំនាំដើម មាននៅទីនេះ៖

    ```console
    C:\Program Files\Dogecoin\daemon> dogecoin-cli
    ```
- ប្រើពាក្យបញ្ជា help សម្រាប់បញ្ជីពាក្យបញ្ជាទាំងអស់ដែលមាន៖

    ```console
    C:\Program Files\Dogecoin\daemon> dogecoin-cli help
    ```
- ដើម្បីទទួលបានជំនួយអំពីពាក្យបញ្ជាជាក់លាក់មួយ៖

    ```console
    C:\Program Files\Dogecoin\daemon> dogecoin-cli help getblock 
    ```

<a id="part-deploying-a-node-3"></a>

សម្រាប់ព័ត៌មានបន្ថែមអំពីការប្រើ Dogecoin CLI សូមមើលផ្នែក [**Dogecoin CLI**](#part-dogecoin-cli)។

### សេចក្តីណែនាំសម្រាប់ macOS (macOS Instructions)

- ក្រោយពេលអ្នកបានទាញយក Dogecoin Core កំណែសម្រាប់ Mac OSX សូមទៅថត Downloads របស់អ្នក ហើយចុចពីរដងលើរូបតំណាង។
- អ្នកនឹងឃើញបង្អួចមួយដែលអនុញ្ញាតឱ្យអ្នកអូស Dogecoin Core ទៅក្នុងថត Applications។ ធ្វើដូច្នេះដើម្បីបញ្ចប់ការដំឡើង។
- ទៅថត Applications របស់អ្នក ហើយបើក Dogecoin Core។
- បើអ្វីៗដំណើរការល្អ Dogecoin Core នឹងចាប់ផ្តើមទាញយកច្បាប់ចម្លងនៃខ្សែសង្វាក់ប្លុក។ ការនេះអាចចំណាយពេលលើសពី ២៤ ម៉ោង ហើយក្នុងករណីខ្លះ រាប់ថ្ងៃ។
- ដើម្បីគាំទ្របណ្តាញ Dogecoin អ្នកត្រូវអនុញ្ញាតការតភ្ជាប់ចូល ដោយបើកច្រក 22556 ក្នុងជញ្ជាំងការពារ និងរ៉ោតទ័ររបស់អ្នក។ សូមទៅផ្នែក[**ការកំណត់រចនាសម្ព័ន្ធបណ្តាញ**](#part-network-configuration) សម្រាប់សេចក្តីណែនាំអំពីរបៀបធ្វើ។

ក្រោយពេលការទាញយកខ្សែសង្វាក់ប្លុកដំបូងបានបញ្ចប់ ហើយអ្នកបានបើកការតភ្ជាប់ចូល Dogecoin Core រួចរាល់សម្រាប់ដំណើរការជាថ្នាំងពេញក្នុងបណ្តាញ។ ទោះយ៉ាងណា អ្នកអាចនៅតែចង់ផ្លាស់ប្តូរការកំណត់ពីរបី។

- ត្រូវប្រាកដថាការតភ្ជាប់ចូលត្រូវបានបើកក្នុង Dogecoin Core របស់អ្នក។ ទៅ Dogecoin Core -> Preferences។ ក្នុងផ្ទាំង Network ជម្រើស "Allow Incoming Connections" ត្រូវតែបានគូសធីក។

    ![ការដំឡើង Dogecoin Core លើ macOS៖ ជម្រើសបណ្តាញ](images/macosx-network-options.png)
- បើអ្នកចង់ឱ្យ Dogecoin Core ចាប់ផ្តើមដោយស្វ័យប្រវត្តិ ពេលអ្នកបើកម៉ាស៊ីន សូមទៅ Dogecoin Core -> Preferences។ ក្នុងផ្ទាំង Main បើកជម្រើស "Start Dogecoin Core on system login"។

    ![ការដំឡើង Dogecoin Core លើ macOS៖ ចាប់ផ្តើមពេលចូលប្រព័ន្ធ](images/macosx-enable-startup.png)
- បើអ្នកចង់ផ្លាស់ប្តូរភាសានៃចំណុចប្រទាក់ សូមទៅ Dogecoin Core -> Preferences។ ក្នុងផ្ទាំង Display អ្នកនឹងអាចប្តូរទៅភាសាមួយ ក្នុងចំណោមភាសាដែល Dogecoin Core គាំទ្របច្ចុប្បន្ន។

    ![ការដំឡើង Dogecoin Core លើ macOS៖ ផ្លាស់ប្តូរភាសា](images/macosx-display-options.png)

### សេចក្តីណែនាំសម្រាប់ Linux (Linux Instructions)

ការដំណើរការថ្នាំង Dogecoin Core លើម៉ាស៊ីន Linux មានលក្ខណៈសាមញ្ញគួរសម។ គម្រោង VPS ដំណើរការល្អណាស់សម្រាប់ថ្នាំងគ្មានអេក្រង់ (headless) ព្រោះជាធម្មតាវាមកជាមួយការតភ្ជាប់បណ្តាញលឿន និងគួរឱ្យទុកចិត្ត ប៉ុន្តែត្រូវប្រាកដថាគម្រោងដែលអ្នកបានជ្រើសរើស រួមមានការផ្ទេរទិន្នន័យគ្រប់គ្រាន់ក្នុងមួយខែ និងទំហំថាសយ៉ាងតិច ៦០GB ដូចដែលបានបញ្ជាក់ក្នុង[ផ្នែកតម្រូវការអប្បបរមា (minimum requirements section)](#part-minimum-requirements)។ តាមឧត្តមគតិ អ្នកគួរដំណើរការពាក្យបញ្ជាខាងក្រោម ជាអ្នកប្រើ Linux ដែលមិនមែន root។ សូមមើលសៀវភៅណែនាំរបស់ការចែកចាយ Linux របស់អ្នក ក្នុងករណីដែលអ្នកមិនមែនជាអ្នកគ្រប់គ្រងម៉ាស៊ីនមេដែលមានបទពិសោធន៍។

- ទាញយកកំណែ Linux ចុងក្រោយ ពី[**ឃ្លាំងកូដ Github របស់ Dogecoin**](https://github.com/dogecoin/dogecoin/releases)៖

    ```console
    shibetoshi:~$ wget https://github.com/dogecoin/dogecoin/releases/download/v1.14.6/dogecoin-1.14.6-x86_64-linux-gnu.tar.gz
    ```
- ពន្លាកញ្ចប់ (untar និង unzip) ដែលអ្នកទើបបានទាញយក។

    ```console
    shibetoshi:~$ tar -xvzf dogecoin-1.14.6-x86_64-linux-gnu.tar.gz
    ```
- ចូលទៅថត bin ក្នុងថតដែល Dogecoin Core ត្រូវបានពន្លា៖

    ```console
    shibetoshi:~$ cd dogecoin-1.14.6/bin
    ```
- ចាប់ផ្តើមដំណើរការដេម៉ុន Dogecoin គ្មានអេក្រង់៖

    ```console
    shibetoshi:~$ dogecoind -daemon
    ```
- បើអ្នកចូលចិត្ត ហើយនេះមិនមែនជាការដំឡើងពីចម្ងាយ អ្នកអាចប្រើ Dogecoin Core កំណែ GUI ជំនួសវិញ៖

    ```console
    shibetoshi:~$ dogecoin-qt
    ```
- ដេម៉ុន Dogecoin ឥឡូវកំពុងចាប់ផ្តើម។
- អ្នកឥឡូវអាចប្រើឧបករណ៍ dogecoin-cli ដើម្បីធ្វើអន្តរកម្មជាមួយចំណុចប្រទាក់ JSON-RPC របស់ Dogecoin Core។ ប្រើពាក្យបញ្ជា help សម្រាប់បញ្ជីពាក្យបញ្ជាទាំងអស់ដែលមាន។

    ```console
    shibetoshi:~$ dogecoin-cli help
    ```
- ដើម្បីទទួលបានជំនួយអំពីពាក្យបញ្ជាជាក់លាក់មួយ៖

    ```console
    shibetoshi:~ dogecoin-cli help getblock 
    ```
- អ្នកអាចតាមដានដំណើរការធ្វើសមកាលកម្ម ដោយអានខ្លឹមសារនៃឯកសារ debug.log ដែលមានក្នុងថតទិន្នន័យ។ ចូលទៅ[ថតទិន្នន័យ (data directory)](#part-data-directory) ហើយវាយពាក្យបញ្ជាខាងក្រោម៖

    ```console
    shibetoshi:~$ tail -f debug.log
    ```
- ក្នុងការរៀបចំភាគច្រើន អ្នកអាចឈប់ "ស្តាប់" លទ្ធផលនៃឯកសារ debug.log ដោយចុច CTRL+C។

សម្រាប់ព័ត៌មានបន្ថែមអំពីការប្រើ Dogecoin CLI សូមមើលផ្នែក [**Dogecoin CLI**](#part-dogecoin-cli)។ ការកំណត់រចនាសម្ព័ន្ធបន្ថែម អាចរកបានក្នុងផ្នែក[**ការកំណត់រចនាសម្ព័ន្ធកម្រិតខ្ពស់**](#part-advanced-configuration)។ ឧទាហរណ៍ បើអ្នកមិនប្រើ Dogecoin Core ជាកាបូប វាអាចជាគំនិតល្អ ដែលត្រូវបិទមុខងារកាបូបទាំងស្រុង។

***

<a id="part-upgrading-dogecoin-core"></a>

## ការដំឡើងកំណែ Dogecoin Core (Upgrading Dogecoin Core)

ក្រោយពេលអ្នកបានដំឡើង និងកំណត់រចនាសម្ព័ន្ធវារួចហើយ ការដំឡើងកំណែពី Dogecoin Core ដែលចេញផ្សាយថ្មីៗ ជាធម្មតាងាយដូចការដំឡើងកំណែកម្មវិធីផ្សេងទៀតណាមួយដែរ។

- បើអ្នកប្រើ Core ជាកាបូប សូម[បម្រុងទុក (make a backup)](https://dogecoin.com/dogepedia/articles/how-to-backup-a-wallet/) ឯកសារកាបូបរបស់អ្នក។ គេណែនាំឱ្យអ្នកធ្វើការបម្រុងទុកជាអត្ថបទធម្មតា (plain text) ដែរ ជាពិសេសបើអ្នកកំពុងដំណើរការ Dogecoin Core កំណែចាស់ជាង។ រក្សាវានៅកន្លែងមានសុវត្ថិភាព ព្រោះនរណាដែលចូលប្រើការបម្រុងទុកបាន អាចចូលប្រើកាបូបរបស់អ្នកបាន។
- បិទ Dogecoin Core របស់អ្នក។ អ្នកអាចធ្វើដូច្នេះ ដោយបិទកម្មវិធី Dogecoin Core GUI ហើយរង់ចាំឱ្យវាបញ្ចប់ដំណើរការបិទ ឬសម្រាប់អ្នកប្រើ CLI ដោយប្រើពាក្យបញ្ជា *dogecoin-cli stop* តាម shell។ ព័ត៌មានបន្ថែមសម្រាប់អ្នកប្រើ CLI មាន[នៅទីនេះ](#part-dogecoin-cli)។
- ពេលរួចរាល់ សូមធ្វើតាមសេចក្តីណែនាំដំឡើងខាងលើ សម្រាប់ប្រព័ន្ធប្រតិបត្តិការបច្ចុប្បន្នរបស់អ្នក។

***

<a id="part-network-configuration"></a>

## ការកំណត់រចនាសម្ព័ន្ធបណ្តាញ (Network Configuration)

តាមលំនាំដើម ក្នុងការរៀបចំភាគច្រើន ថ្នាំង Dogecoin Core របស់អ្នកអាចនឹងបង្កើតបានតែការតភ្ជាប់ចេញ (outbound connection) ប៉ុណ្ណោះ។ ដើម្បីគាំទ្របណ្តាញ Dogecoin អ្នកត្រូវតែអនុញ្ញាតការតភ្ជាប់ចូលតាមច្រក 22556។

អាស្រ័យលើការរៀបចំបណ្តាញមូលដ្ឋាន (local network) របស់អ្នក ការនេះអាចត្រូវការការកំណត់រចនាសម្ព័ន្ធបន្ថែមក្នុងរ៉ោតទ័រ និង/ឬក្នុងម៉ូដឹម (modem) របស់អ្នក ហើយច្បាប់បន្ថែមមួយចំនួនក្នុងជញ្ជាំងការពាររបស់អ្នក។

ជាដំបូងបង្អស់ អ្នកនឹងត្រូវពិនិត្យថាតើការតភ្ជាប់ចូលដំណើរការឬទេ។ ពេលការតភ្ជាប់ចូលមិនត្រូវបានបើក Dogecoin Core នឹងអាចបង្កើតបានតែការតភ្ជាប់ចេញ ៨ ប៉ុណ្ណោះ។ បើចំនួនការតភ្ជាប់សរុបនៃថ្នាំងរបស់អ្នកលើសពី ៨ មានន័យថាថ្នាំងរបស់អ្នកកំពុងអនុញ្ញាតការតភ្ជាប់ចូល។

អ្នកអាចពិនិត្យចំនួន និងប្រភេទនៃការតភ្ជាប់បានយ៉ាងងាយ ដោយប្រើ Dogecoin Core GUI។ បើអ្នកមើលជ្រុងខាងក្រោមស្តាំនៃបង្អួច Dogecoin Core អ្នកនឹងឃើញរូបតំណាងមួយដែលបង្ហាញស្ថានភាពបណ្តាញបច្ចុប្បន្ន។ ដាក់ព្រួញកណ្តុរលើរូបតំណាង (កុំចុច) ហើយផ្ទាំងលេចឡើងមួយគួរបង្ហាញចំនួនការតភ្ជាប់សរុប។

![Dogecoin Core GUI៖ ដាក់ព្រួញកណ្តុរពីលើដើម្បីមើលចំនួនការតភ្ជាប់](images/windows-connection-hover-debug.png)

ឬមួយ ចូលទៅម៉ឺនុយ Help -> Debug ហើយអ្នកគួរឃើញទិដ្ឋភាពទូទៅលម្អិតនៃស្ថានភាពបណ្តាញរបស់អ្នក។

![Dogecoin Core GUI៖ ព័ត៌មានបំបាត់កំហុសបណ្តាញ](images/windows-connection-debug.png)

ក្នុងឧទាហរណ៍ទាំងពីរនេះ មានតែការតភ្ជាប់ចូលប៉ុណ្ណោះដែលត្រូវបានបើក។

បើអ្នកប្រើ Dogecoin CLI អ្នកអាចពិនិត្យចំនួនការតភ្ជាប់សរុប ដោយប្រើពាក្យបញ្ជា *getconnectioncount*៖

```console
shibetoshi:~$ dogecoin-cli getconnectioncount
12
```

ក្នុងករណីនេះ ដោយសារមានការតភ្ជាប់សកម្មលើសពី ៨ យើងដឹងថាថ្នាំងកំពុងអនុញ្ញាតការតភ្ជាប់ចូលរួចហើយ។

សូមចាំថា ថ្នាំងរបស់អ្នកនឹងអាចទទួលការតភ្ជាប់ចូល តែក្រោយពេលវាបានទាញយកច្បាប់ចម្លងពេញលេញនៃខ្សែសង្វាក់ប្លុកប៉ុណ្ណោះ។ រង់ចាំឱ្យដំណាក់កាលធ្វើសមកាលកម្មបញ្ចប់ រួចរង់ចាំប៉ុន្មានម៉ោងទៀត មុនពេលពិនិត្យថាតើការតភ្ជាប់ចូលដំណើរការឬទេ។

#### បញ្ជូនបន្តច្រក 22556 ក្នុងរ៉ោតទ័ររបស់អ្នក (Forward Port 22556 in your router)

ជំហាននេះជាធម្មតាមិនចាំបាច់ទេ បើអ្នកកំពុងដំណើរការ Dogecoin Core ក្នុងម៉ាស៊ីនមេ VPS ព្រោះសេវាភាគច្រើននឹងអនុញ្ញាតឱ្យការតភ្ជាប់ចូលទាំងអស់ទៅដល់ម៉ាស៊ីនមេរបស់អ្នក។ ទោះយ៉ាងណា ក្នុងករណីខ្លះ អ្នកផ្តល់សេវាខ្លះអាចមានជញ្ជាំងការពារនៅពីមុខម៉ាស៊ីនមេរបស់អ្នកមែន។ ក្នុងករណីនោះ អ្នកអាចត្រូវសុំផ្នែកជំនួយអតិថិជនរបស់ពួកគេ ឱ្យបញ្ជូនបន្តច្រក 22556 ជូនអ្នក។

ក្នុងផ្ទះភាគច្រើន កុំព្យូទ័រភ្ជាប់ទៅអ៊ីនធឺណិតតាមម៉ូដឹម ឬរ៉ោតទ័រ ដែលត្រូវបានកំណត់ឱ្យទប់ស្កាត់ការតភ្ជាប់ចូលទៅច្រកភាគច្រើន។ ដើម្បីបញ្ជូនបន្តច្រក 22556 អ្នកនឹងត្រូវធ្វើតាមជំហានខាងក្រោម។ សូមមើលសៀវភៅណែនាំរបស់រ៉ោតទ័រ សម្រាប់សេចក្តីណែនាំជាក់លាក់។

- ចូលទៅផ្ទាំងបញ្ជា (control panel) របស់រ៉ោតទ័រ ដោយប្រើកម្មវិធីរុករកអ៊ីនធឺណិត (internet browser) របស់អ្នក។ ជាធម្មតា រ៉ោតទ័រភាគច្រើនមានផ្ទាំងបញ្ជាដែលអាចចូលបាននៅ https://192.168.0.1 ឬនៅ https://192.168.1.1។ ជួនកាល មានស្លាកមួយបិទនៅខាងក្រោម ឬចំហៀងរ៉ោតទ័រ ដែលបង្ហាញ IP។
- ចូល (login) ទៅក្នុងផ្ទាំងបញ្ជារបស់រ៉ោតទ័រ។ អ្នកនឹងត្រូវប្រើឈ្មោះអ្នកប្រើ និងពាក្យសម្ងាត់ ដែលក្រុមហ៊ុនផលិតរ៉ោតទ័របានផ្តល់។ ជួនកាល មានស្លាកមួយបិទនៅខាងក្រោម ឬចំហៀងរ៉ោតទ័រ ដែលបង្ហាញពាក្យសម្ងាត់អ្នកគ្រប់គ្រង។ ទាំងនេះជាពាក្យសម្ងាត់លំនាំដើមទូទៅមួយចំនួន ដែលក្រុមហ៊ុនផលិតរ៉ោតទ័រពេញនិយមប្រើ៖

    ក្រុមហ៊ុនផលិត | ឈ្មោះអ្នកប្រើ | ពាក្យសម្ងាត់
    -------------|----------|---------
    D-Link       |  admin   | (ទទេ)
    Netgear      |  admin   | password
    Linksys      |  admin   | admin
    Asus         |  admin   | admin
    DrayTek      |  admin   | admin
    ZyXel        |  admin   | 1234
    TP-Link      |  admin   | admin
    Belkin       |  admin   | (ទទេ)

- ក្នុងផ្ទាំងបញ្ជារបស់រ៉ោតទ័រ កំណត់ IP ថេរ (static IP) ឱ្យម៉ាស៊ីនដែលដំណើរការ Dogecoin Core។ ជាធម្មតា ការនេះធ្វើនៅក្នុងទំព័រពិធីការកំណត់រចនាសម្ព័ន្ធម៉ាស៊ីនបែបឌីណាមិក (Dynamic Host Configuration Protocol, DHCP)។
- ក្នុងផ្ទាំងបញ្ជារបស់រ៉ោតទ័រ កំណត់ការបញ្ជូនបន្តច្រក (port forwarding) ដោយបញ្ជូនបន្តចរាចរណ៍ចូលទាំងអស់ទៅច្រក 22556 ពីរ៉ោតទ័ររបស់អ្នក ទៅ IP ថេរ ដែលអ្នកបានកំណត់ឱ្យម៉ាស៊ីនដែលដំណើរការ Dogecoin Core។

#### បើកច្រក 22556 ក្នុងការកំណត់ជញ្ជាំងការពាររបស់អ្នក (Open Port 22556 in your firewall configuration)

ចុងក្រោយ ក្នុងការរៀបចំ និងប្រព័ន្ធប្រតិបត្តិការខ្លះ អ្នកក៏នឹងត្រូវបើកច្រក 22556 ក្នុងម៉ាស៊ីនដែលបានដំឡើង Dogecoin Core ដែរ។ សេចក្តីណែនាំដើម្បីធ្វើដូច្នេះ ខុសគ្នាពីប្រព័ន្ធប្រតិបត្តិការមួយទៅប្រព័ន្ធប្រតិបត្តិការមួយ។ កម្មវិធីកម្ចាត់មេរោគខ្លះអាចរួមមានជញ្ជាំងការពារ។ សូមមើលសៀវភៅណែនាំដែលអ្នកអភិវឌ្ឍន៍បានផ្តល់។

- [សេចក្តីណែនាំសម្រាប់ Windows 10 និង 11 (Windows 10 & 11 Instructions)](https://docs.microsoft.com/en-us/windows/security/threat-protection/windows-firewall/create-an-inbound-port-rule)
- [សេចក្តីណែនាំសម្រាប់ macOS (ជាធម្មតាមិនចាំបាច់ ព្រោះជញ្ជាំងការពារត្រូវបានបិទតាមលំនាំដើម) (macOS Instructions (usually unnecessary; the firewall is disabled by default))](https://support.apple.com/en-us/HT201642)
- [សេចក្តីណែនាំសម្រាប់ Ubuntu៖ ជញ្ជាំងការពារ UFW (Ubuntu Instructions: UFW Firewall)](https://ubuntu.com/server/docs/security-firewall)

***

<a id="part-advanced-configuration"></a>

## ការកំណត់រចនាសម្ព័ន្ធកម្រិតខ្ពស់ (Advanced Configuration)

Dogecoin Core អាចកំណត់រចនាសម្ព័ន្ធបានយ៉ាងច្រើន។ ការកំណត់សម្រាប់ដេម៉ុន Dogecoin Core ឬ Dogecoin Core GUI អាចប្រើជាអាគុយម៉ង់ ពេលចាប់ផ្តើម Dogecoin Core ឬអាចរក្សាទុកក្នុងឯកសារ dogecoin.conf ដែលគួរដាក់ក្នុង[ថតទិន្នន័យ (data directory)](#part-dogecoin-cli)។

ដើម្បីចាប់ផ្តើម Dogecoin GUI ជាមួយការកំណត់ផ្ទាល់ខ្លួន៖

```
dogecoind-qt -maxconnections=50 -datadir=/dogecoin/data
```

ដើម្បីចាប់ផ្តើមដេម៉ុន Dogecoin ជាមួយការកំណត់ផ្ទាល់ខ្លួន៖

```
dogecoind -maxconnections=50 -datadir=/dogecoin/data -daemon
```

ឬមួយ អ្នកអាចរក្សាទុកការកំណត់ក្នុងឯកសារ *dogecoin.conf* ហើយវានឹងត្រូវអនុវត្តរាល់ពេលដែលអ្នកចាប់ផ្តើម Dogecoin Core៖

```
datadir=/dogecoin/data
maxconnections=50
```

អ្នកអាចទទួលបានបញ្ជីការកំណត់ទាំងអស់ដែលមាន ដោយប្រើពាក្យបញ្ជា *help*៖

```console
shibetoshi:~$ dogecoind -help
```

ថត examples នៃឃ្លាំងកូដ Github របស់ Dogecoin រួមមានឯកសារ dogecoin.conf មួយ ជាមួយការពន្យល់ស៊ីជម្រៅអំពីការកំណត់ផ្សេងៗ។ មើលវា[នៅទីនេះ](https://github.com/dogecoin/dogecoin/blob/master/contrib/debian/examples/dogecoin.conf)។

#### ទីតាំងទៅ dogecoin.conf (Path to dogecoin.conf)

អ្នកអាចបញ្ជាក់ទីតាំងផ្ទាល់ខ្លួនទៅ dogecoin.conf ពេលចាប់ផ្តើម Dogecoin Core។

សម្រាប់ Dogecoin Core GUI៖

```
dogecoind-qt -conf=/cheemz/dogecoin.conf
```

សម្រាប់ដេម៉ុន Dogecoin Core៖

```
dogecoind -conf=/cheemz/dogecoin.conf
```

#### កំណត់កម្រៃបញ្ជូនបន្តអប្បបរមា (Set the Minimum Relay Fee)

ក្នុងនាមជាប្រតិបត្តិករថ្នាំង អ្នកអាចកំណត់កម្រៃបញ្ជូនបន្តអប្បបរមា (minimum relay fee) សម្រាប់ថ្នាំងរបស់អ្នក។ ប្រតិបត្តិការ (transaction) ដែលមានកម្រៃក្រោមចំនួននេះ (គិតជា DOGE/kB) នឹងមិនត្រូវបានថ្នាំងរបស់អ្នកបញ្ជូនបន្តទេ។ លំនាំដើម៖ 0.001។

```
minrelaytxfee=<amt>
```

#### កំណត់កម្រៃបញ្ជូនបន្តអតិបរមា (Set the Maximum Relay Fee)

ប្រតិបត្តិការដែលមានកម្រៃសរុបអតិបរមាលើសពីចំនួននេះ (គិតជា DOGE) នឹងមិនត្រូវបានបញ្ជូនបន្តទេ។ លំនាំដើម៖ 100.00។

```
maxtxfee=<amt>
```

#### ទទួលពាក្យបញ្ជា RPC (Accept RPC Commands)

បើកពាក្យបញ្ជា RPC សម្រាប់ dogecoind និង dogecoin-qt។ ចំណុចប្រទាក់នេះបើកនៅលើច្រក 25555។

```
server=1
```

<a id="part-advanced-configuration-2"></a>

#### ឈ្មោះអ្នកប្រើ និងពាក្យសម្ងាត់ RPC (លែងណែនាំឱ្យប្រើ) (RPC Username and Password (deprecated))

ពេលធ្វើអន្តរកម្មជាមួយចំណុចប្រទាក់ RPC ត្រូវការការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ (authentication)។ Dogecoin Core ប្រើខូគី (cookie) ចៃដន្យមួយ ពេលគ្មានព័ត៌មានសម្គាល់ខ្លួន (credentials) ត្រូវបានផ្តល់។ អ្នកប្រើប្រាស់អាចកំណត់ឈ្មោះអ្នកប្រើ និងពាក្យសម្ងាត់ សម្រាប់ចូលប្រើចំណុចប្រទាក់ RPC។ **ត្រូវប្រុងប្រយ័ត្នបំផុត កុំឱ្យលាតត្រដាងកាបូប។ នរណាក៏ដោយដែលមានព័ត៌មានសម្គាល់ខ្លួន RPC មានសិទ្ធិចូលប្រើកាបូបរបស់អ្នកពេញលេញ។ ឈ្មោះអ្នកប្រើ និងពាក្យសម្ងាត់មិនត្រូវបានអ៊ិនគ្រីបទេ ពេលភ្ជាប់ទៅម៉ាស៊ីនមេ RPC ពីចម្ងាយ។**

```
rpcuser=shibetoshi
rpcpassword=impossibletoguesspassword
```

#### RPC Auth

ជំនួសឱ្យការរក្សាទុកពាក្យសម្ងាត់ធម្មតាក្នុងឯកសារកំណត់រចនាសម្ព័ន្ធ អ្នកអាចរក្សាទុកហាស (hash) របស់វាវិញ។ កម្មវិធីភ្ញៀវ (client) អាចភ្ជាប់ជាធម្មតា ដោយប្រើអាគុយម៉ង់ rpcuser និង rpcpassword។ ទម្រង់គឺ៖

```
rpcauth=<USERNAME>:<SALT>$<HASH>
```

ស្គ្រីប (script) python សម្រាប់បង្កើតព័ត៌មានសម្គាល់ខ្លួនរបស់អ្នកប្រើ មានបញ្ចូលក្នុង[ថត share/rpcuser (share/rpcuser directory)](https://github.com/dogecoin/dogecoin/tree/master/share/rpcuser) ក្នុងឃ្លាំងកូដ Github របស់ Dogecoin។

#### ការចង RPC (RPC Bind)

ចង (bind) ទៅអាសយដ្ឋានដែលបានផ្តល់ ដើម្បីស្តាប់ការតភ្ជាប់ JSON-RPC។ **ត្រូវប្រុងប្រយ័ត្នបំផុត កុំឱ្យលាតត្រដាងកាបូប។ នរណាក៏ដោយដែលមានព័ត៌មានសម្គាល់ខ្លួន RPC មានសិទ្ធិចូលប្រើកាបូបរបស់អ្នកពេញលេញ។**

```
rpcbind=<addr>
```

#### IP ដែលអនុញ្ញាតសម្រាប់ RPC (RPC Allow IPs)

អនុញ្ញាតការតភ្ជាប់ JSON-RPC តែពី IP ដែលបានបញ្ជាក់។ បញ្ជាក់ច្រើនដង ដើម្បីអនុញ្ញាតការតភ្ជាប់ពី IP ច្រើន។ **ត្រូវប្រុងប្រយ័ត្នបំផុត កុំឱ្យលាតត្រដាងកាបូប។ នរណាក៏ដោយដែលមានព័ត៌មានសម្គាល់ខ្លួន RPC មានសិទ្ធិចូលប្រើកាបូបរបស់អ្នកពេញលេញ។**

```
rpcallowip=<addr>
```

#### ច្រក RPC (RPC Port)

ចងទៅច្រកដែលបានផ្តល់ ដើម្បីស្តាប់ការតភ្ជាប់ JSON-RPC (លំនាំដើម៖ 25555)។ **ត្រូវប្រុងប្រយ័ត្នបំផុត កុំឱ្យលាតត្រដាងកាបូប។ នរណាក៏ដោយដែលមានព័ត៌មានសម្គាល់ខ្លួន RPC មានសិទ្ធិចូលប្រើកាបូបរបស់អ្នកពេញលេញ។**

```
rpcport=<port>
```

#### ថតទិន្នន័យផ្ទាល់ខ្លួន (Custom Data Directory)

អ្នកអាចកំណត់ទីតាំងផ្ទាល់ខ្លួនសម្រាប់ថតទិន្នន័យ។

```
datadir=/dogecoin/data
```

#### ថតបម្រុងទុកផ្ទាល់ខ្លួន (Dogecoin Core កំណែ > 1.14.6) (Custom Backup Directory (Dogecoin Core versions > 1.14.6))

អ្នកអាចកំណត់ទីតាំងផ្ទាល់ខ្លួន សម្រាប់ថតដែលប្រើរក្សាទុកការបម្រុងទុក ពេលប្រើពាក្យបញ្ជា CLI *dumpwallet* និង *backupwallet*។

```
backupdir=/Users/Cheemz/SecretCannolo/
```

<a id="part-advanced-configuration-3"></a>

#### បិទមុខងារកាបូប (Disable Wallet Functionality)

បើអ្នកដំណើរការ Dogecoin Core ដើម្បីគាំទ្របណ្តាញ អ្នកប្រហែលជាមិនប្រើវាជាកាបូប Dogecoin ដែរទេ។ ដើម្បីបិទមុខងារកាបូប សូមប្រើការកំណត់ *disablewallet*។

```
disablewallet=1
```

#### ចងទៅ IP មួយ (Bind to an IP)

ចងទៅអាសយដ្ឋានដែលបានផ្តល់ ហើយស្តាប់លើវាជានិច្ច។

```
bind=<ipaddress>
```

#### កាត់បន្ថយចរាចរណ៍ និងការប្រើកម្រិតបញ្ជូនទិន្នន័យ (Reduce Traffic and Bandwidth Usage)

ដើម្បីកាត់បន្ថយការប្រើកម្រិតបញ្ជូនទិន្នន័យ អ្នកអាចកាត់បន្ថយចំនួនការតភ្ជាប់ និងចរាចរណ៍ ដែល Dogecoin Core អនុញ្ញាត។ តាមលំនាំដើម Dogecoin Core អនុញ្ញាតការតភ្ជាប់រហូតដល់ ១២៥ ដោយ ៨ ជាការតភ្ជាប់ចេញ។

អ្នកអាចកាត់បន្ថយចំនួនការតភ្ជាប់អតិបរមា ដោយប្រើការកំណត់ *maxconnection*។ បើអ្នកមានកម្រិតបញ្ជូនទិន្នន័យមានកំណត់ សូមចាប់ផ្តើមដោយចំនួនការតភ្ជាប់អតិបរមាទាបជាង ហើយបង្កើនវាបន្តិចម្តងៗ។ ការតភ្ជាប់ ៥០ អាចជាតម្លៃចាប់ផ្តើមល្អ។

```
maxconnections=50
```

អ្នកអាចកាត់បន្ថយបរិមាណអតិបរមានៃកម្រិតបញ្ជូនទិន្នន័យ ដែលប្រើដើម្បីផ្តល់ប្លុក (block) ប្រវត្តិសាស្ត្រ (ប្លុកដែលផ្តល់ជូន ពេលថ្នាំងថ្មីកំពុងធ្វើសមកាលកម្មជាលើកដំបូង)។ ការនេះនឹងកាត់បន្ថយការប្រើកម្រិតបញ្ជូនទិន្នន័យយ៉ាងខ្លាំង៖

```
maxuploadtarget=<MiB per day>
```

#### កំណត់ថ្នាំងតាមចំណូលចិត្តផ្ទាល់ខ្លួន (Personalize Your Node)

បើអ្នកចង់បន្ថែមអត្ថបទមួយឃ្លាទៅក្នុង user agent ដែលថ្នាំងរបស់អ្នកផ្សាយ អ្នកអាចប្រើការកំណត់ *uacomment*។ បើអ្នកដំណើរការថ្នាំងពីផ្ទះផ្ទាល់ខ្លួន ហើយមិនចង់បង្ហាញអត្តសញ្ញាណរបស់អ្នក គេណែនាំកុំឱ្យបញ្ចូលព័ត៌មានដែលបញ្ជាក់អត្តសញ្ញាណ។

```
uacomment=Cheemz
```

***

<a id="part-dogecoin-cli"></a>

## Dogecoin CLI

Dogecoin CLI គឺជាឧបករណ៍ដែលអនុញ្ញាតឱ្យអ្នកចូលប្រើចំណុចប្រទាក់ JSON-RPC ដែលមកជាមួយ Dogecoin Core។ គេណែនាំឱ្យអ្នកស្វែងយល់ពាក្យបញ្ជាផ្សេងៗដែលបានរាយ ពេលប្រើពាក្យបញ្ជា *help* ដែលពាក្យបញ្ជានឹងត្រូវបានបែងចែកជាប្រភេទយ៉ាងមានរបៀប។

ឃ្លាំងកូដ Github មាន[សេចក្តីណែនាំល្អមួយអំពីការប្រើឧបករណ៍ Dogecoin CLI (good introduction to using the Dogecoin CLI tool)](https://github.com/dogecoin/dogecoin/blob/master/doc/getting-started.md)។

```console
shibetoshi:~$ dogecoin-cli help
```

គិតត្រឹម Dogecoin Core 1.14.6 នេះជាលទ្ធផលនៃពាក្យបញ្ជា៖

```console
    == Blockchain ==
    getbestblockhash
    getblock "blockhash" ( verbose )
    getblockchaininfo
    getblockcount
    getblockhash height
    getblockheader "hash" ( verbose )
    getchaintips
    getdifficulty
    getmempoolancestors txid (verbose)
    getmempooldescendants txid (verbose)
    getmempoolentry txid
    getmempoolinfo
    getrawmempool ( verbose )
    gettxout "txid" n ( include_mempool )
    gettxoutproof ["txid",...] ( blockhash )
    gettxoutsetinfo
    preciousblock "blockhash"
    pruneblockchain
    verifychain ( checklevel nblocks )
    verifytxoutproof "proof"

    == Control ==
    getinfo
    getmemoryinfo
    help ( "command" )
    stop

    == Generating ==
    generate nblocks ( maxtries auxpow )
    generatetoaddress nblocks address (maxtries auxpow)

    == Mining ==
    createauxblock <address>
    getauxblock (hash auxpow)
    getblocktemplate ( TemplateRequest )
    getmininginfo
    getnetworkhashps ( nblocks height )
    prioritisetransaction <txid> <priority delta> <fee delta>
    submitauxblock <hash> <auxpow>
    submitblock "hexdata" ( "jsonparametersobject" )

    == Network ==
    addnode "node" "add|remove|onetry"
    clearbanned
    disconnectnode "address" 
    getaddednodeinfo ( "node" )
    getconnectioncount
    getnettotals
    getnetworkinfo
    getpeerinfo
    listbanned
    ping
    setban "subnet" "add|remove" (bantime) (absolute)
    setmaxconnections
    setnetworkactive true|false

    == Rawtransactions ==
    createrawtransaction [{"txid":"id","vout":n},...] {"address":amount,"data":"hex",...} ( locktime )
    decoderawtransaction "hexstring"
    decodescript "hexstring"
    fundrawtransaction "hexstring" ( options )
    getrawtransaction "txid" ( verbose )
    sendrawtransaction "hexstring" ( allowhighfees )
    signrawtransaction "hexstring" ( [{"txid":"id","vout":n,"scriptPubKey":"hex","redeemScript":"hex"},...] ["privatekey1",...] sighashtype )

    == Util ==
    createmultisig nrequired ["key",...]
    estimatefee nblocks
    estimatepriority nblocks
    estimatesmartfee nblocks
    estimatesmartpriority nblocks
    signmessagewithprivkey "privkey" "message"
    validateaddress "address"
    verifymessage "address" "signature" "message"

    == Wallet ==
    abandontransaction "txid"
    addmultisigaddress nrequired ["key",...] ( "account" )
    addwitnessaddress "address"
    backupwallet "destination"
    bumpfee "txid" ( options ) 
    dumpprivkey "address"
    dumpwallet "filename"
    getaccount "address"
    getaccountaddress "account"
    getaddressesbyaccount "account"
    getbalance ( "account" minconf include_watchonly )
    getnewaddress ( "account" )
    getrawchangeaddress
    getreceivedbyaccount "account" ( minconf )
    getreceivedbyaddress "address" ( minconf )
    gettransaction "txid" ( include_watchonly )
    getunconfirmedbalance
    getwalletinfo
    importaddress "address" ( "label" rescan p2sh )
    importmulti "requests" "options"
    importprivkey "dogecoinprivkey" ( "label" ) ( rescan )
    importprunedfunds
    importpubkey "pubkey" ( "label" rescan )
    importwallet "filename"
    keypoolrefill ( newsize )
    listaccounts ( minconf include_watchonly)
    listaddressgroupings
    listlockunspent
    listreceivedbyaccount ( minconf include_empty include_watchonly)
    listreceivedbyaddress ( minconf include_empty include_watchonly)
    listsinceblock ( "blockhash" target_confirmations include_watchonly)
    liststucktransactions ( verbose include_watchonly )
    listtransactions ( "account" count skip include_watchonly)
    listunspent ( minconf maxconf  ["addresses",...] [include_unsafe] [query_options])
    lockunspent unlock ([{"txid":"txid","vout":n},...])
    move "fromaccount" "toaccount" amount ( minconf "comment" )
    removeprunedfunds "txid"
    rescan ( "height" )
    sendfrom "fromaccount" "toaddress" amount ( minconf "comment" "comment_to" )
    sendmany "fromaccount" {"address":amount,...} ( minconf "comment" ["address",...] )
    sendtoaddress "address" amount ( "comment" "comment_to" subtractfeefromamount )
    setaccount "address" "account"
    settxfee amount
    signmessage "address" "message"
    walletlock
    walletpassphrase "passphrase" timeout
    walletpassphrasechange "oldpassphrase" "newpassphrase"
```

អ្នកក៏អាចទទួលបានជំនួយ និងព័ត៌មានអំពីពាក្យបញ្ជាណាមួយ ដោយប្រើពាក្យបញ្ជា *help* ជាមួយអាគុយម៉ង់បន្ថែម៖

```console
shibetoshi:~$ dogecoin-cli help <command>
```

ពាក្យបញ្ជាមានប្រយោជន៍មួយចំនួន មានរាយខាងក្រោម។

#### ការគ្រប់គ្រងដេម៉ុន Dogecoin Core របស់អ្នក (Managing your Dogecoin Core daemon)

- អ្នកអាចបញ្ឈប់ដេម៉ុន Dogecoin Core របស់អ្នកដោយរលូន ដោយប្រើពាក្យបញ្ជា *stop*៖

    ```console
    shibetoshi:~$ dogecoin-cli stop
    ```
- ទទួលព័ត៌មានអំពីថ្នាំងរបស់អ្នក៖

    ```console
    shibetoshi:~$ dogecoin-cli getinfo
    ```
- ស្កេនខ្សែសង្វាក់ប្លុកឡើងវិញ ពីប្លុកជាក់លាក់មួយ (ចាប់ពី Dogecoin Core 1.14.6)៖

    ពាក្យបញ្ជានេះអនុញ្ញាតឱ្យប្រតិបត្តិករថ្នាំងស្កេនខ្សែសង្វាក់ឡើងវិញ ដើម្បីរកប្រតិបត្តិការកាបូប ចាប់ពីកម្ពស់ (height) ណាមួយ។

    ```console
    shibetoshi:~$ dogecoin-cli rescan <block height>
    ```

<a id="part-dogecoin-cli-2"></a>

- ទទួលចំនួនការតភ្ជាប់សរុប៖

    ```console
    shibetoshi:~$ dogecoin-cli getconnectioncount
    ```
- កំណត់ចំនួនការតភ្ជាប់អតិបរមា (ចាប់ពី Dogecoin Core 1.14.6)៖

    ```console
    shibetoshi:~$ dogecoin-cli setmaxconnections <desired_amount>
    ```
- បន្ថែមថ្នាំងមួយទៅបញ្ជី addnode៖

    ```console
    shibetoshi:~$ dogecoin-cli addnode <addr> add
    ```
- ដកថ្នាំងមួយចេញពីបញ្ជី addnode៖

    ```console
    shibetoshi:~$ dogecoin-cli addnode <addr> add
    ```
- ផ្តាច់ការតភ្ជាប់ពីថ្នាំងមួយ៖

    ```console
    shibetoshi:~$ dogecoin-cli disconnectnode <addr>
    ```
- ទទួលព័ត៌មានអំពីដំណើរការខ្សែសង្វាក់ប្លុក៖

    ```console
    shibetoshi:~$ dogecoin-cli getblockchaininfo
    ```
- ទទួលព័ត៌មានអំពីប្លុកជាក់លាក់មួយ៖

    ```console
    shibetoshi:~$ dogecoin-cli getblock <blockhash>
    ```
- ទទួលព័ត៌មានអំពីប្រតិបត្តិការជាក់លាក់មួយ៖

    ```console
    shibetoshi:~$ dogecoin-cli gettransaction <txid>
    ```
- រាយ និងស្វែងយល់ប្រតិបត្តិការ "ជាប់គាំង (stuck)" (ចាប់ពី Dogecoin Core 1.14.6)៖

    បើអ្នកប្រើថ្នាំង Dogecoin របស់អ្នក ដើម្បីផ្ញើ និងទទួលប្រតិបត្តិការ វាអាចមានប្រយោជន៍ ក្នុងការរកប្រតិបត្តិការ "ជាប់គាំង" (មិនទាន់ត្រូវបានជីក និងមិននៅក្នុងអាងរង់ចាំ (mempool)) មុនពេលដំឡើងកំណែគោលការណ៍កម្រៃ និងចំនួនល្អិត (dust) មូលដ្ឋាន ដែលអាចអនុញ្ញាតឱ្យប្រតិបត្តិការចាស់ៗដែលត្រូវគេភ្លេច "រួចពីជាប់គាំង" ដោយសារគោលការណ៍ធូររលុងជាង។

វិធីសាស្ត្រ (method) នេះអាចហៅដោយ៖

```console
shibetoshi:~$ dogecoin-cli liststucktransactions
```

ជាទូទៅ គេណែនាំឱ្យអ្នកស្វែងយល់ និង "លេង" ជាមួយពាក្យបញ្ជាផ្សេងៗដែលមាន។ គ្មានវិធីណាល្អជាងនេះសម្រាប់រៀនទេ។ ចំណុចប្រទាក់ JSON-RPC អាចប្រើដើម្បីអភិវឌ្ឍសេវា និងធ្វើឱ្យការគ្រប់គ្រងថ្នាំង Dogecoin Core របស់អ្នកមានលក្ខណៈស្វ័យប្រវត្តិ។

***

<a id="part-finding-help-as-a-dogecoin-node-operator"></a>

## ការស្វែងរកជំនួយក្នុងនាមជាប្រតិបត្តិករថ្នាំង Dogecoin (Finding Help as a Dogecoin Node Operator)

មានសហគមន៍មួយចំនួនដែលអ្នកអាចរកជំនួយ ក្នុងការរៀបចំ និងដំណើរការថ្នាំងរបស់អ្នក។ លើ reddit អ្នកអាចសួរសំណួរនៅ [r/dogecoin](https://www.reddit.com/r/dogecoin/) ឬ [r/dogeducation](https://www.reddit.com/r/dogeducation/)។ ជំនួយក៏អាចរកបានលើបណ្តាញសង្គមផ្សេងទៀតដែរ ព្រោះមានសហគមន៍ Shibe ដ៏សកម្ម ដែលកំពុងដំណើរការថ្នាំង Dogecoin។

<a id="source-reference"></a>

## ឯកសារយោងដើម (Original Reference)

The Dogecoin Foundation, "Operate a Dogecoin Node," [https://dogecoin.com/dogepedia/how-tos/operating-a-node/](https://dogecoin.com/dogepedia/how-tos/operating-a-node/), accessed 2026-12-26.
