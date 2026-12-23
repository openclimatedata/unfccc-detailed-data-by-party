CSV files of UNFCCC emissions data, downloaded from the UNFCCC ["Detailed Data By Party"](https://ghgdi.unfccc.int/convention/detailed-data-by-party) interface.

For the previous Data Interface see also the [GHG data from UNFCCC](https://unfccc.int/process-and-meetings/transparency-and-reporting/greenhouse-gas-data/ghg-data-unfccc/ghg-data-from-unfccc)
pages.

[![DOI](https://www.zenodo.org/badge/DOI/10.5281/zenodo.1300334.svg)](https://doi.org/10.5281/zenodo.1300334)

Maintainer:

- Robert Gieseke (<rob.g@web.de>)


## Data

The data for convention submissions is made available here in two CSV files, one for Annex I and one for Non-Annex I parties.
Is generated from the Excel exports to a "wide" CSV format, with base year (for Annex I) and individual years as columns.

The current release contains data donwloaded in December 2026 from the UNFCCC [GHG Data Interface](https://ghgdi.unfccc.int):

> On 4 November 2026, the secretariat made available the GHG Data Interface using the infrastructure of the Climate Data Hub.
> The updated interface incorporates the latest information reported by Parties under the Convention, the Kyoto Protocol and the Paris Agreement as at 31 August 2026

See also the notes and source lists at <https://ghgdi.unfccc.int/>

Footnotes from the data interface:

> Note 1: The reporting and review requirements for GHG inventories are different for Annex I and non-Annex I Parties. The format in which data on emissions/removals from the forestry sector are reported also differs between Annex I and non-Annex I Parties.
>
> Note 2: Base year data in the data interface refer to the base year under the Climate Change Convention (UNFCCC).
>
> Note 3: "–" means "No data available"
>
> Note 4: Data displayed on the data interface are presented "as received" from Parties. The publication of Party submissions on this website does not imply the expression of any opinion whatsoever on the part of the UNFCCC or the Secretariat of the United Nations concerning the legal status of any country, territory, city or area or of its authorities, or concerning the delimitation of its frontiers or boundaries as may be referred to in any of the submissions.
>
> Note 5: Data expressed in CO2 equivalent are based on the global warming potential values (GWPs) used by Parties in their submissions. Please refer to the “Notes on GHG data” for additional information.


## Processing

To generate CSV files for Annex I and Non-Annex I from the exported Excel files run


```shell
uv run scripts/process_annex_one.py
uv run scripts/process_non_annex_one.py
```

## License

The [UNFCCC website](https://unfccc.int/this-site/terms-of-use) states:

> All official texts, data and documents, including low resolution webcast transmissions, are in the public domain and may be freely downloaded, copied and printed provided no change to the content is introduced, and the source is duly acknowledged.

The aggregated CSV files are licensed under [CC-BY](https://creativecommons.org/licenses/by/4.0/legalcode)
