# Mục 2.4: giảm nghẽn, hết hàng, tăng client

Cách đọc và danh sách bảng: [README](README.md).

## Bảng 2.4.1

Chia slot ở 64 client, một món.

| Cấu hình | Chỉ số | Báo cáo | Tính lại | Khớp | Lượt đo gốc |
| --- | --- | ---: | ---: | :---: | --- |
| MySQL, trừ có điều kiện | TPS | 426 | 425,8 | có | [1](../../results/official/2.2-aws/mysql/runs/1b814af28aa3475598474419a80ac6e6/result.json) [2](../../results/official/2.2-aws/mysql/runs/31fda3c6448a4a528d9d37004eb36863/result.json) [3](../../results/official/2.2-aws/mysql/runs/92c00db092d04d5a9bc2e24954dc0028/result.json) |
| MySQL, 1 slot, lô 50 | TPS | 397 | 396,7 | có | [1](../../results/official/2.2-aws/mysql/runs/3cfc043b6c724175988420caab3607de/result.json) [2](../../results/official/2.2-aws/mysql/runs/5f38f5443a3948ac8848492a73f4a6dc/result.json) [3](../../results/official/2.2-aws/mysql/runs/f903b081a76f450ca2d5820e5842544c/result.json) |
| MySQL, 3 slot, lô 50 | TPS | 992 | 992,3 | có | [1](../../results/official/2.2-aws/mysql/runs/567b29798d2a4f12ba31a1c5dbd182ee/result.json) [2](../../results/official/2.2-aws/mysql/runs/9a004320787740b6ad4a0d1c9dd83bb5/result.json) [3](../../results/official/2.2-aws/mysql/runs/d4fdba589586414eabfaacfb44c3c55c/result.json) |
| MySQL, 9 slot, lô 50 | TPS | 1.847 | 1.846,7 | có | [1](../../results/official/2.2-aws/mysql/runs/5956df137f404873999d4b62a478055f/result.json) [2](../../results/official/2.2-aws/mysql/runs/870abf8efd5949e29f5d49ab2ec26ba9/result.json) [3](../../results/official/2.2-aws/mysql/runs/8ef43edba22a42f099fd7b9f566edc37/result.json) |
| MySQL, 27 slot, lô 50 | TPS | 2.741 | 2.741,2 | có | [1](../../results/official/2.2-aws/mysql/runs/0c557cf861fa4f1097dcb7737c2d3c4c/result.json) [2](../../results/official/2.2-aws/mysql/runs/a744e0eee9cc43b8baf9e151741ace7d/result.json) [3](../../results/official/2.2-aws/mysql/runs/c56e5e2ff7af4e81ac6a32a8e02b5cc7/result.json) |
| MongoDB, trừ có điều kiện | TPS | 673 | 672,7 | có | [1](../../results/official/2.2-aws/mongo/runs/35bc8fe99a5840e9ac0248f3c3a719ce/result.json) [2](../../results/official/2.2-aws/mongo/runs/38894296d8d14378be2ec200dc3b540f/result.json) [3](../../results/official/2.2-aws/mongo/runs/6eafab3906b849fabeef406ae302f74c/result.json) |
| MongoDB, 1 slot, lô 50 | TPS | 808 | 807,5 | có | [1](../../results/official/2.2-aws/mongo/runs/65983a06cf564c7ead64cb795a355bc6/result.json) [2](../../results/official/2.2-aws/mongo/runs/b163be390d7b40f5aa06306f145e648f/result.json) [3](../../results/official/2.2-aws/mongo/runs/e24dd1f5302a4b1986e4420328e23e46/result.json) |
| MongoDB, 3 slot, lô 50 | TPS | 1.603 | 1.602,8 | có | [1](../../results/official/2.2-aws/mongo/runs/93e7d6676aa6420c87187bf3696219ec/result.json) [2](../../results/official/2.2-aws/mongo/runs/b3044fac9a564bad83558758b77d03b7/result.json) [3](../../results/official/2.2-aws/mongo/runs/ec1bc696360c482489bc0a86389be7d9/result.json) |
| MongoDB, 9 slot, lô 50 | TPS | 2.854 | 2.854,0 | có | [1](../../results/official/2.2-aws/mongo/runs/0eab299e1c5d4073ba57ace296c94d3b/result.json) [2](../../results/official/2.2-aws/mongo/runs/b17ed9106dce46fcb058ab07d186bc2c/result.json) [3](../../results/official/2.2-aws/mongo/runs/cc778acab0544ed2baf8d3218494dd33/result.json) |
| MongoDB, 27 slot, lô 50 | TPS | 3.955 | 3.954,8 | có | [1](../../results/official/2.2-aws/mongo/runs/d137e877e04e4a2c89018f8782ad3fc0/result.json) [2](../../results/official/2.2-aws/mongo/runs/ed021d6a05fa4e29bc5d9a0c57ac4e2d/result.json) [3](../../results/official/2.2-aws/mongo/runs/f1cf44ad1f9c4571aa81d348c6ca45a4/result.json) |
| TiDB, trừ có điều kiện | TPS | 255 | 255,4 | có | [1](../../results/official/2.2-aws/tidb3/runs/30648d6ec264412893157248f596d3f9/result.json) [2](../../results/official/2.2-aws/tidb3/runs/94a881110fca43348ee8fcc2553a90a5/result.json) [3](../../results/official/2.2-aws/tidb3/runs/a167fa819ee94daaa85e9a44f4be8540/result.json) |
| TiDB, 1 slot, lô 50 | TPS | 229 | 229,1 | có | [1](../../results/official/2.2-aws/tidb3/runs/4fb7ffd2c11e466f91de6a2a08dcd365/result.json) [2](../../results/official/2.2-aws/tidb3/runs/54066d45464c404a822500939d5495e0/result.json) [3](../../results/official/2.2-aws/tidb3/runs/772907f55d404074b4341210d00269fa/result.json) |
| TiDB, 3 slot, lô 50 | TPS | 588 | 588,3 | có | [1](../../results/official/2.2-aws/tidb3/runs/25c59576d25549d7a261fd1926107ef9/result.json) [2](../../results/official/2.2-aws/tidb3/runs/81990a096e264b36accfbb7b7246dba9/result.json) [3](../../results/official/2.2-aws/tidb3/runs/c0ab4c093816425b8e58ae4710c2eb7e/result.json) |
| TiDB, 9 slot, lô 50 | TPS | 1.286 | 1.286,4 | có | [1](../../results/official/2.2-aws/tidb3/runs/021b6a958a8843878acef77e6e4fab6b/result.json) [2](../../results/official/2.2-aws/tidb3/runs/b8add99c2d394e5ba40caa35d17a5d24/result.json) [3](../../results/official/2.2-aws/tidb3/runs/ef1bb069e785471aba318c5a0386f319/result.json) |
| TiDB, 27 slot, lô 50 | TPS | 2.157 | 2.156,9 | có | [1](../../results/official/2.2-aws/tidb3/runs/233eae0af64142db8d38cb4f4024eb89/result.json) [2](../../results/official/2.2-aws/tidb3/runs/264aebb5ff9d4c9183c48b26a71dc115/result.json) [3](../../results/official/2.2-aws/tidb3/runs/bb2cc32e9ba84c49be65171e9f9998cf/result.json) |

## Bảng 2.4.2

Cấp mã đơn theo lô, 9 slot, 64 client.

| Cấu hình | Chỉ số | Báo cáo | Tính lại | Khớp | Lượt đo gốc |
| --- | --- | ---: | ---: | :---: | --- |
| MySQL, một món, không lô | TPS | 1.504 | 1.504,5 | có | [1](../../results/official/2.2-aws/mysql/runs/521bad4414f843cbb122e7563bb97090/result.json) [2](../../results/official/2.2-aws/mysql/runs/606bc6aef5f24124ac89601693224872/result.json) [3](../../results/official/2.2-aws/mysql/runs/ded64bd8608c48dca8025da60027c990/result.json) |
| MySQL, một món, lô 50 | TPS | 1.847 | 1.846,7 | có | [1](../../results/official/2.2-aws/mysql/runs/5956df137f404873999d4b62a478055f/result.json) [2](../../results/official/2.2-aws/mysql/runs/870abf8efd5949e29f5d49ab2ec26ba9/result.json) [3](../../results/official/2.2-aws/mysql/runs/8ef43edba22a42f099fd7b9f566edc37/result.json) |
| MySQL, θ = 0,9, không lô | TPS | 1.423 | 1.423,3 | có | [1](../../results/official/2.2-aws/mysql/runs/08d8f7cd0f2f437db5ec43032b6538d7/result.json) [2](../../results/official/2.2-aws/mysql/runs/83ede854f83e4c63bce537703c480a5f/result.json) [3](../../results/official/2.2-aws/mysql/runs/d405e26698864c60923e3f1a46cfefb1/result.json) |
| MySQL, θ = 0,9, lô 50 | TPS | 1.786 | 1.785,5 | có | [1](../../results/official/2.2-aws/mysql/runs/2a61cb86a073430fa490f63150485fbe/result.json) [2](../../results/official/2.2-aws/mysql/runs/4245caaf6bfc4116bda56e1b0fe8f774/result.json) [3](../../results/official/2.2-aws/mysql/runs/61e6f3cf65ef4ef9952be9a7369110ec/result.json) |
| MongoDB, một món, không lô | TPS | 1.893 | 1.892,8 | có | [1](../../results/official/2.2-aws/mongo/runs/2e9ae979bfef4093ba80573a9a114850/result.json) [2](../../results/official/2.2-aws/mongo/runs/3313d3f8caf9450daa548bf6cb1847d0/result.json) [3](../../results/official/2.2-aws/mongo/runs/91690749df5745e1bdcd59a48649e868/result.json) |
| MongoDB, một món, lô 50 | TPS | 2.854 | 2.854,0 | có | [1](../../results/official/2.2-aws/mongo/runs/0eab299e1c5d4073ba57ace296c94d3b/result.json) [2](../../results/official/2.2-aws/mongo/runs/b17ed9106dce46fcb058ab07d186bc2c/result.json) [3](../../results/official/2.2-aws/mongo/runs/cc778acab0544ed2baf8d3218494dd33/result.json) |
| MongoDB, θ = 0,9, không lô | TPS | 1.874 | 1.874,4 | có | [1](../../results/official/2.2-aws/mongo/runs/219ccea5c1e84071a8430175508d6b0b/result.json) [2](../../results/official/2.2-aws/mongo/runs/801a85997f6448f2ac83ab7f73d68854/result.json) [3](../../results/official/2.2-aws/mongo/runs/81ec55c544f54ded8b30428f318130d2/result.json) |
| MongoDB, θ = 0,9, lô 50 | TPS | 3.060 | 3.059,6 | có | [1](../../results/official/2.2-aws/mongo/runs/34e1d4a2cd624343b621c130c9c1c627/result.json) [2](../../results/official/2.2-aws/mongo/runs/ad6e6bd3ca7a438cbedc2abd525fc969/result.json) [3](../../results/official/2.2-aws/mongo/runs/f64b349e6e3b4e7b8c6c1dd8eda14ee8/result.json) |
| TiDB, một món, không lô | TPS | 958 | 957,5 | có | [1](../../results/official/2.2-aws/tidb3/runs/4a55e5181a094488b97d3b9b7662ce08/result.json) [2](../../results/official/2.2-aws/tidb3/runs/be47eee045a64ebea817986471cdcb60/result.json) [3](../../results/official/2.2-aws/tidb3/runs/db374d12bc444351a1915a21a95c965d/result.json) |
| TiDB, một món, lô 50 | TPS | 1.286 | 1.286,4 | có | [1](../../results/official/2.2-aws/tidb3/runs/021b6a958a8843878acef77e6e4fab6b/result.json) [2](../../results/official/2.2-aws/tidb3/runs/b8add99c2d394e5ba40caa35d17a5d24/result.json) [3](../../results/official/2.2-aws/tidb3/runs/ef1bb069e785471aba318c5a0386f319/result.json) |
| TiDB, θ = 0,9, không lô | TPS | 912 | 911,9 | có | [1](../../results/official/2.2-aws/tidb3/runs/089bf1bfe0fb4b1691f7f40bff834e3b/result.json) [2](../../results/official/2.2-aws/tidb3/runs/22c72dcee5e149db823546440e502948/result.json) [3](../../results/official/2.2-aws/tidb3/runs/365ecaa1307e40b8ae449c5cf58de9bc/result.json) |
| TiDB, θ = 0,9, lô 50 | TPS | 2.276 | 2.276,1 | có | [1](../../results/official/2.2-aws/tidb3/runs/d481ba57fbf644de9e6e02cbdbb23539/result.json) [2](../../results/official/2.2-aws/tidb3/runs/d930846322734bf9a12b5525bd81e4ab/result.json) [3](../../results/official/2.2-aws/tidb3/runs/f7f9f4ce1b8c46b383ddc0930858ea9a/result.json) |

## Bảng 2.4.3

Chia slot và điều tiết, tải vòng mở, 256 client.

| Cấu hình | Chỉ số | Báo cáo | Tính lại | Khớp | Lượt đo gốc |
| --- | --- | ---: | ---: | :---: | --- |
| MongoDB, 1500 yêu cầu/giây, chia slot | TPS | 1.500 | 1.500,2 | có | [1](../../results/official/2.2-aws/mongo-t3-p2-postfix/runs/00dc138342d74658bc0f7bc09bc61b95/result.json) [2](../../results/official/2.2-aws/mongo-t3-p2-postfix/runs/404d47ad4cfa428eaf119362815ded8d/result.json) [3](../../results/official/2.2-aws/mongo-t3-p2-postfix/runs/6cea3fda2d3c4c6baab2624126db2731/result.json) |
| MongoDB, 1500 yêu cầu/giây, chia slot | p99 (ms) | 28 | 27,9 | có | [1](../../results/official/2.2-aws/mongo-t3-p2-postfix/runs/00dc138342d74658bc0f7bc09bc61b95/result.json) [2](../../results/official/2.2-aws/mongo-t3-p2-postfix/runs/404d47ad4cfa428eaf119362815ded8d/result.json) [3](../../results/official/2.2-aws/mongo-t3-p2-postfix/runs/6cea3fda2d3c4c6baab2624126db2731/result.json) |
| MongoDB, 1500 yêu cầu/giây, điều tiết | TPS | 1.500 | 1.500,2 | có | [1](../../results/official/2.2-aws/mongo-t3/runs/0c72416f4d4e49e5955e6426c16462db/result.json) [2](../../results/official/2.2-aws/mongo-t3/runs/33f2657f6fef44de8bb12d4c2fa8cd3c/result.json) [3](../../results/official/2.2-aws/mongo-t3/runs/a488859bdb314c01a4f17acc135f9b24/result.json) |
| MongoDB, 1500 yêu cầu/giây, điều tiết | p99 (ms) | 28 | 27,6 | có | [1](../../results/official/2.2-aws/mongo-t3/runs/0c72416f4d4e49e5955e6426c16462db/result.json) [2](../../results/official/2.2-aws/mongo-t3/runs/33f2657f6fef44de8bb12d4c2fa8cd3c/result.json) [3](../../results/official/2.2-aws/mongo-t3/runs/a488859bdb314c01a4f17acc135f9b24/result.json) |
| MongoDB, 2500 yêu cầu/giây, chia slot | TPS | 2.500 | 2.500,0 | có | [1](../../results/official/2.2-aws/mongo-t3-p2-postfix/runs/4a263138cf8a43daabc99af434ec6e6a/result.json) [2](../../results/official/2.2-aws/mongo-t3-p2-postfix/runs/5f7e6338064348079ed232a8f9724a8d/result.json) [3](../../results/official/2.2-aws/mongo-t3-p2-postfix/runs/93d8f0ed1d93412999e5e4e838c823f8/result.json) |
| MongoDB, 2500 yêu cầu/giây, chia slot | p99 (ms) | 77 | 76,8 | có | [1](../../results/official/2.2-aws/mongo-t3-p2-postfix/runs/4a263138cf8a43daabc99af434ec6e6a/result.json) [2](../../results/official/2.2-aws/mongo-t3-p2-postfix/runs/5f7e6338064348079ed232a8f9724a8d/result.json) [3](../../results/official/2.2-aws/mongo-t3-p2-postfix/runs/93d8f0ed1d93412999e5e4e838c823f8/result.json) |
| MongoDB, 2500 yêu cầu/giây, điều tiết | TPS | 2.500 | 2.500,1 | có | [1](../../results/official/2.2-aws/mongo-t3/runs/5d1eea06803446f59f7d25f90e9f335d/result.json) [2](../../results/official/2.2-aws/mongo-t3/runs/ae60e73e34a44494b49c8c91423cd9cc/result.json) [3](../../results/official/2.2-aws/mongo-t3/runs/f7bcecbcf8f44043ba52fe2c669d363f/result.json) |
| MongoDB, 2500 yêu cầu/giây, điều tiết | p99 (ms) | 61 | 60,9 | có | [1](../../results/official/2.2-aws/mongo-t3/runs/5d1eea06803446f59f7d25f90e9f335d/result.json) [2](../../results/official/2.2-aws/mongo-t3/runs/ae60e73e34a44494b49c8c91423cd9cc/result.json) [3](../../results/official/2.2-aws/mongo-t3/runs/f7bcecbcf8f44043ba52fe2c669d363f/result.json) |
| MongoDB, 3100 yêu cầu/giây, chia slot | TPS | 3.099 | 3.099,5 | có | [1](../../results/official/2.2-aws/mongo-t3-p2-postfix/runs/58f288630ed246aa974d30e17ef8627c/result.json) [2](../../results/official/2.2-aws/mongo-t3-p2-postfix/runs/61bfdb276189469bba3c208d1503afa3/result.json) [3](../../results/official/2.2-aws/mongo-t3-p2-postfix/runs/a4386953768845b9b5deb635610b2a33/result.json) |
| MongoDB, 3100 yêu cầu/giây, chia slot | p99 (ms) | 315 | 315,1 | có | [1](../../results/official/2.2-aws/mongo-t3-p2-postfix/runs/58f288630ed246aa974d30e17ef8627c/result.json) [2](../../results/official/2.2-aws/mongo-t3-p2-postfix/runs/61bfdb276189469bba3c208d1503afa3/result.json) [3](../../results/official/2.2-aws/mongo-t3-p2-postfix/runs/a4386953768845b9b5deb635610b2a33/result.json) |
| MongoDB, 3100 yêu cầu/giây, điều tiết | TPS | 3.100 | 3.099,9 | có | [1](../../results/official/2.2-aws/mongo-t3/runs/7d888fafaebc4c2fb3da82b4d02e129e/result.json) [2](../../results/official/2.2-aws/mongo-t3/runs/8054ca59cf1f43c69f595e54c1bf3b70/result.json) [3](../../results/official/2.2-aws/mongo-t3/runs/92e5505e6a1d4872bffce90edf707562/result.json) |
| MongoDB, 3100 yêu cầu/giây, điều tiết | p99 (ms) | 96 | 96,1 | có | [1](../../results/official/2.2-aws/mongo-t3/runs/7d888fafaebc4c2fb3da82b4d02e129e/result.json) [2](../../results/official/2.2-aws/mongo-t3/runs/8054ca59cf1f43c69f595e54c1bf3b70/result.json) [3](../../results/official/2.2-aws/mongo-t3/runs/92e5505e6a1d4872bffce90edf707562/result.json) |
| MongoDB, 3700 yêu cầu/giây, chia slot | TPS | 3.699 | 3.698,7 | có | [1](../../results/official/2.2-aws/mongo-t3-p2-postfix/runs/2fb8754d77e3424d98901822c14617b8/result.json) [2](../../results/official/2.2-aws/mongo-t3-p2-postfix/runs/3a3d036b6d4d462ab7c275bbc5b8bc03/result.json) [3](../../results/official/2.2-aws/mongo-t3-p2-postfix/runs/97bc319c5d204582ba37593481d392cf/result.json) |
| MongoDB, 3700 yêu cầu/giây, chia slot | p99 (ms) | 327 | 327,0 | có | [1](../../results/official/2.2-aws/mongo-t3-p2-postfix/runs/2fb8754d77e3424d98901822c14617b8/result.json) [2](../../results/official/2.2-aws/mongo-t3-p2-postfix/runs/3a3d036b6d4d462ab7c275bbc5b8bc03/result.json) [3](../../results/official/2.2-aws/mongo-t3-p2-postfix/runs/97bc319c5d204582ba37593481d392cf/result.json) |
| MongoDB, 3700 yêu cầu/giây, điều tiết | TPS | 3.700 | 3.699,7 | có | [1](../../results/official/2.2-aws/mongo-t3/runs/5c9d0e37bee64ac9bd6a464ab6cc1a99/result.json) [2](../../results/official/2.2-aws/mongo-t3/runs/cc306a2a9871434782df324e6cd58883/result.json) [3](../../results/official/2.2-aws/mongo-t3/runs/cd18088777664514b02d3847b998799f/result.json) |
| MongoDB, 3700 yêu cầu/giây, điều tiết | p99 (ms) | 67 | 66,9 | có | [1](../../results/official/2.2-aws/mongo-t3/runs/5c9d0e37bee64ac9bd6a464ab6cc1a99/result.json) [2](../../results/official/2.2-aws/mongo-t3/runs/cc306a2a9871434782df324e6cd58883/result.json) [3](../../results/official/2.2-aws/mongo-t3/runs/cd18088777664514b02d3847b998799f/result.json) |
| MySQL, 900 yêu cầu/giây, chia slot | TPS | 900 | 900,3 | có | [1](../../results/official/2.2-aws/mysql-t3/runs/24a0ef97b6f340f091bbb4cb33e38c4a/result.json) [2](../../results/official/2.2-aws/mysql-t3/runs/9e5e8eb1de4f41f7936df0e7af04b5c8/result.json) [3](../../results/official/2.2-aws/mysql-t3/runs/e4bfc773261a42c3bb59b20f11f7d443/result.json) |
| MySQL, 900 yêu cầu/giây, chia slot | p99 (ms) | 50 | 50,5 | có | [1](../../results/official/2.2-aws/mysql-t3/runs/24a0ef97b6f340f091bbb4cb33e38c4a/result.json) [2](../../results/official/2.2-aws/mysql-t3/runs/9e5e8eb1de4f41f7936df0e7af04b5c8/result.json) [3](../../results/official/2.2-aws/mysql-t3/runs/e4bfc773261a42c3bb59b20f11f7d443/result.json) |
| MySQL, 900 yêu cầu/giây, điều tiết | TPS | 900 | 900,3 | có | [1](../../results/official/2.2-aws/mysql-t3/runs/55100d2b2a51454c9e4c58d4c257d4cd/result.json) [2](../../results/official/2.2-aws/mysql-t3/runs/6cf46c71b76a48f2b1310286372f9d49/result.json) [3](../../results/official/2.2-aws/mysql-t3/runs/d9abade5865a45ce8004ac8b88cc19c8/result.json) |
| MySQL, 900 yêu cầu/giây, điều tiết | p99 (ms) | 48 | 47,7 | có | [1](../../results/official/2.2-aws/mysql-t3/runs/55100d2b2a51454c9e4c58d4c257d4cd/result.json) [2](../../results/official/2.2-aws/mysql-t3/runs/6cf46c71b76a48f2b1310286372f9d49/result.json) [3](../../results/official/2.2-aws/mysql-t3/runs/d9abade5865a45ce8004ac8b88cc19c8/result.json) |
| MySQL, 1450 yêu cầu/giây, chia slot | TPS | 1.450 | 1.450,1 | có | [1](../../results/official/2.2-aws/mysql-t3/runs/bc5e1c7003c2442b95da216dccd4fdde/result.json) [2](../../results/official/2.2-aws/mysql-t3/runs/c480bdfc282143948ec4b64451bd19a5/result.json) [3](../../results/official/2.2-aws/mysql-t3/runs/ec51811873a741538fb7a8b429cc2369/result.json) |
| MySQL, 1450 yêu cầu/giây, chia slot | p99 (ms) | 93 | 93,0 | có | [1](../../results/official/2.2-aws/mysql-t3/runs/bc5e1c7003c2442b95da216dccd4fdde/result.json) [2](../../results/official/2.2-aws/mysql-t3/runs/c480bdfc282143948ec4b64451bd19a5/result.json) [3](../../results/official/2.2-aws/mysql-t3/runs/ec51811873a741538fb7a8b429cc2369/result.json) |
| MySQL, 1450 yêu cầu/giây, điều tiết | TPS | 1.450 | 1.450,1 | có | [1](../../results/official/2.2-aws/mysql-t3/runs/1d03542116274c9483e7c6dfd97f57d2/result.json) [2](../../results/official/2.2-aws/mysql-t3/runs/9ffa8d409f5b44eaa676ab76452933fc/result.json) [3](../../results/official/2.2-aws/mysql-t3/runs/bfaa9a249b5243929c6340a16c9799e0/result.json) |
| MySQL, 1450 yêu cầu/giây, điều tiết | p99 (ms) | 74 | 74,2 | có | [1](../../results/official/2.2-aws/mysql-t3/runs/1d03542116274c9483e7c6dfd97f57d2/result.json) [2](../../results/official/2.2-aws/mysql-t3/runs/9ffa8d409f5b44eaa676ab76452933fc/result.json) [3](../../results/official/2.2-aws/mysql-t3/runs/bfaa9a249b5243929c6340a16c9799e0/result.json) |
| MySQL, 1800 yêu cầu/giây, chia slot | TPS | 1.798 | 1.798,4 | có | [1](../../results/official/2.2-aws/mysql-t3/runs/4f7f98210cea474d802dc472751448c5/result.json) [2](../../results/official/2.2-aws/mysql-t3/runs/6fd9171a56924e97816fc8c730eb21a5/result.json) [3](../../results/official/2.2-aws/mysql-t3/runs/dafc8244630146f481f5c03b2b42f61a/result.json) |
| MySQL, 1800 yêu cầu/giây, chia slot | p99 (ms) | 580 | 580,0 | có | [1](../../results/official/2.2-aws/mysql-t3/runs/4f7f98210cea474d802dc472751448c5/result.json) [2](../../results/official/2.2-aws/mysql-t3/runs/6fd9171a56924e97816fc8c730eb21a5/result.json) [3](../../results/official/2.2-aws/mysql-t3/runs/dafc8244630146f481f5c03b2b42f61a/result.json) |
| MySQL, 1800 yêu cầu/giây, điều tiết | TPS | 1.303 | 1.302,7 | có | [1](../../results/official/2.2-aws/mysql-t3/runs/75ac462754f94851a47e3e687cb9cbcd/result.json) [2](../../results/official/2.2-aws/mysql-t3/runs/8ff61865b1dc415a80641630f1da7a70/result.json) [3](../../results/official/2.2-aws/mysql-t3/runs/ca1ac0b7fbc4419d813459ba69a3b799/result.json) |
| MySQL, 1800 yêu cầu/giây, điều tiết | p99 (ms) | 4.796 | 4.796,2 | có | [1](../../results/official/2.2-aws/mysql-t3/runs/75ac462754f94851a47e3e687cb9cbcd/result.json) [2](../../results/official/2.2-aws/mysql-t3/runs/8ff61865b1dc415a80641630f1da7a70/result.json) [3](../../results/official/2.2-aws/mysql-t3/runs/ca1ac0b7fbc4419d813459ba69a3b799/result.json) |
| MySQL, 2200 yêu cầu/giây, chia slot | TPS | 2.055 | 2.055,2 | có | [1](../../results/official/2.2-aws/mysql-t3/runs/04c3e88839d74570b3d6cc4f6fa58ec2/result.json) [2](../../results/official/2.2-aws/mysql-t3/runs/d2d57df864e942c29c9bbe35086689da/result.json) [3](../../results/official/2.2-aws/mysql-t3/runs/e16bb863cda64705ac0bdc102a95a266/result.json) |
| MySQL, 2200 yêu cầu/giây, chia slot | p99 (ms) | 1.750 | 1.750,4 | có | [1](../../results/official/2.2-aws/mysql-t3/runs/04c3e88839d74570b3d6cc4f6fa58ec2/result.json) [2](../../results/official/2.2-aws/mysql-t3/runs/d2d57df864e942c29c9bbe35086689da/result.json) [3](../../results/official/2.2-aws/mysql-t3/runs/e16bb863cda64705ac0bdc102a95a266/result.json) |
| MySQL, 2200 yêu cầu/giây, điều tiết | TPS | 1.100 | 1.099,8 | có | [1](../../results/official/2.2-aws/mysql-t3/runs/014f1a3baa52480db16824043d7091a1/result.json) [2](../../results/official/2.2-aws/mysql-t3/runs/66e91a4e9d2c446e9b7c58afc28cb63f/result.json) [3](../../results/official/2.2-aws/mysql-t3/runs/ad6da1fc42534b1fa864ef8ded480496/result.json) |
| MySQL, 2200 yêu cầu/giây, điều tiết | p99 (ms) | 4.990 | 4.990,1 | có | [1](../../results/official/2.2-aws/mysql-t3/runs/014f1a3baa52480db16824043d7091a1/result.json) [2](../../results/official/2.2-aws/mysql-t3/runs/66e91a4e9d2c446e9b7c58afc28cb63f/result.json) [3](../../results/official/2.2-aws/mysql-t3/runs/ad6da1fc42534b1fa864ef8ded480496/result.json) |

## Bảng 2.4.4

Độ nhạy theo ngưỡng p99, MySQL, 256 client.

| Cấu hình | Chỉ số | Báo cáo | Tính lại | Khớp | Lượt đo gốc |
| --- | --- | ---: | ---: | :---: | --- |
| 1800 yêu cầu/giây, chia slot | TPS | 1.788 | 1.787,9 | có | [1](../../results/official/2.2-aws/mysql-p3sens/runs/169e7c452402423c90d7d78176bae73b/result.json) [2](../../results/official/2.2-aws/mysql-p3sens/runs/208e0abfe72948d89d1a003afd082784/result.json) [3](../../results/official/2.2-aws/mysql-p3sens/runs/b84ad3debca14a928839f16c2595edd5/result.json) |
| 1800 yêu cầu/giây, chia slot | p99 (ms) | 555 | 554,7 | có | [1](../../results/official/2.2-aws/mysql-p3sens/runs/169e7c452402423c90d7d78176bae73b/result.json) [2](../../results/official/2.2-aws/mysql-p3sens/runs/208e0abfe72948d89d1a003afd082784/result.json) [3](../../results/official/2.2-aws/mysql-p3sens/runs/b84ad3debca14a928839f16c2595edd5/result.json) |
| 1800 yêu cầu/giây, điều tiết, ngưỡng 500 ms | TPS | 1.399 | 1.398,8 | có | [1](../../results/official/2.2-aws/mysql-p3sens/runs/1c5d5d4bb2544e72ba1e1d2bcd353459/result.json) [2](../../results/official/2.2-aws/mysql-p3sens/runs/ef5d0167bb2e472d9984499c838d2936/result.json) [3](../../results/official/2.2-aws/mysql-p3sens/runs/f9c5e83a50b049d28548cb97fa5b7bdf/result.json) |
| 1800 yêu cầu/giây, điều tiết, ngưỡng 500 ms | p99 (ms) | 4.712 | 4.712,3 | có | [1](../../results/official/2.2-aws/mysql-p3sens/runs/1c5d5d4bb2544e72ba1e1d2bcd353459/result.json) [2](../../results/official/2.2-aws/mysql-p3sens/runs/ef5d0167bb2e472d9984499c838d2936/result.json) [3](../../results/official/2.2-aws/mysql-p3sens/runs/f9c5e83a50b049d28548cb97fa5b7bdf/result.json) |
| 1800 yêu cầu/giây, điều tiết, ngưỡng 500 ms (lặp lại) | TPS | 1.383 | 1.383,2 | có | [1](../../results/official/2.2-aws/mysql-p3sens/runs/16a05bafeebd4204a4900693900e413d/result.json) [2](../../results/official/2.2-aws/mysql-p3sens/runs/66c7cc24ecf6455699eeb990c90aae5f/result.json) [3](../../results/official/2.2-aws/mysql-p3sens/runs/dfd96b82edef4d1aadc900c60333749c/result.json) |
| 1800 yêu cầu/giây, điều tiết, ngưỡng 500 ms (lặp lại) | p99 (ms) | 4.216 | 4.215,7 | có | [1](../../results/official/2.2-aws/mysql-p3sens/runs/16a05bafeebd4204a4900693900e413d/result.json) [2](../../results/official/2.2-aws/mysql-p3sens/runs/66c7cc24ecf6455699eeb990c90aae5f/result.json) [3](../../results/official/2.2-aws/mysql-p3sens/runs/dfd96b82edef4d1aadc900c60333749c/result.json) |
| 1800 yêu cầu/giây, điều tiết, ngưỡng 1000 ms | TPS | 1.800 | 1.800,0 | có | [1](../../results/official/2.2-aws/mysql-p3sens/runs/563a68ee997b4220b86779f123ba8900/result.json) [2](../../results/official/2.2-aws/mysql-p3sens/runs/6d52e8628bec4409a42acb3c3c594c42/result.json) [3](../../results/official/2.2-aws/mysql-p3sens/runs/834d476179964613a53f0ba2b01bbdc7/result.json) |
| 1800 yêu cầu/giây, điều tiết, ngưỡng 1000 ms | p99 (ms) | 598 | 597,8 | có | [1](../../results/official/2.2-aws/mysql-p3sens/runs/563a68ee997b4220b86779f123ba8900/result.json) [2](../../results/official/2.2-aws/mysql-p3sens/runs/6d52e8628bec4409a42acb3c3c594c42/result.json) [3](../../results/official/2.2-aws/mysql-p3sens/runs/834d476179964613a53f0ba2b01bbdc7/result.json) |
| 1800 yêu cầu/giây, điều tiết, ngưỡng 2000 ms | TPS | 1.799 | 1.799,0 | có | [1](../../results/official/2.2-aws/mysql-p3sens/runs/122b6193f3b145fb8405391390a29c54/result.json) [2](../../results/official/2.2-aws/mysql-p3sens/runs/4a056796dcdb4a70950b471781df60b4/result.json) [3](../../results/official/2.2-aws/mysql-p3sens/runs/7040b62d233c4be2825ed1c938740169/result.json) |
| 1800 yêu cầu/giây, điều tiết, ngưỡng 2000 ms | p99 (ms) | 608 | 608,0 | có | [1](../../results/official/2.2-aws/mysql-p3sens/runs/122b6193f3b145fb8405391390a29c54/result.json) [2](../../results/official/2.2-aws/mysql-p3sens/runs/4a056796dcdb4a70950b471781df60b4/result.json) [3](../../results/official/2.2-aws/mysql-p3sens/runs/7040b62d233c4be2825ed1c938740169/result.json) |
| 2200 yêu cầu/giây, chia slot | TPS | 2.041 | 2.040,8 | có | [1](../../results/official/2.2-aws/mysql-p3sens/runs/353156f209ba417e93fb3834a1a5e43d/result.json) [2](../../results/official/2.2-aws/mysql-p3sens/runs/76ab8cd822874a42a135ec79fa5a93d4/result.json) [3](../../results/official/2.2-aws/mysql-p3sens/runs/89efbad836754b699092576136dfad28/result.json) |
| 2200 yêu cầu/giây, chia slot | p99 (ms) | 1.736 | 1.736,4 | có | [1](../../results/official/2.2-aws/mysql-p3sens/runs/353156f209ba417e93fb3834a1a5e43d/result.json) [2](../../results/official/2.2-aws/mysql-p3sens/runs/76ab8cd822874a42a135ec79fa5a93d4/result.json) [3](../../results/official/2.2-aws/mysql-p3sens/runs/89efbad836754b699092576136dfad28/result.json) |
| 2200 yêu cầu/giây, điều tiết, ngưỡng 500 ms | TPS | 1.071 | 1.070,5 | có | [1](../../results/official/2.2-aws/mysql-p3sens/runs/1bb7c6dc809c47b7b27ddf9544daf388/result.json) [2](../../results/official/2.2-aws/mysql-p3sens/runs/d235ad66f8b24f80a4b9c059283d3686/result.json) [3](../../results/official/2.2-aws/mysql-p3sens/runs/e85c5887fe7d4df3ac95c1d8847cec0e/result.json) |
| 2200 yêu cầu/giây, điều tiết, ngưỡng 500 ms | p99 (ms) | 5.172 | 5.172,4 | có | [1](../../results/official/2.2-aws/mysql-p3sens/runs/1bb7c6dc809c47b7b27ddf9544daf388/result.json) [2](../../results/official/2.2-aws/mysql-p3sens/runs/d235ad66f8b24f80a4b9c059283d3686/result.json) [3](../../results/official/2.2-aws/mysql-p3sens/runs/e85c5887fe7d4df3ac95c1d8847cec0e/result.json) |
| 2200 yêu cầu/giây, điều tiết, ngưỡng 500 ms (lặp lại) | TPS | 1.070 | 1.069,8 | có | [1](../../results/official/2.2-aws/mysql-p3sens/runs/2e099d7dab364d949693c295866fe969/result.json) [2](../../results/official/2.2-aws/mysql-p3sens/runs/ac8eaaa40f544f46ab76ab72393752a0/result.json) [3](../../results/official/2.2-aws/mysql-p3sens/runs/dc0f89290d57442382839b13f2a66443/result.json) |
| 2200 yêu cầu/giây, điều tiết, ngưỡng 500 ms (lặp lại) | p99 (ms) | 5.005 | 5.004,8 | có | [1](../../results/official/2.2-aws/mysql-p3sens/runs/2e099d7dab364d949693c295866fe969/result.json) [2](../../results/official/2.2-aws/mysql-p3sens/runs/ac8eaaa40f544f46ab76ab72393752a0/result.json) [3](../../results/official/2.2-aws/mysql-p3sens/runs/dc0f89290d57442382839b13f2a66443/result.json) |
| 2200 yêu cầu/giây, điều tiết, ngưỡng 1000 ms | TPS | 1.908 | 1.908,0 | có | [1](../../results/official/2.2-aws/mysql-p3sens/runs/40c3e0db6b8a41b188fc043cc534b012/result.json) [2](../../results/official/2.2-aws/mysql-p3sens/runs/dd0d667ec7b94dbfb836d637c076278c/result.json) [3](../../results/official/2.2-aws/mysql-p3sens/runs/f8e0387a4ff44117ba0a11ae77911a1d/result.json) |
| 2200 yêu cầu/giây, điều tiết, ngưỡng 1000 ms | p99 (ms) | 2.128 | 2.127,5 | có | [1](../../results/official/2.2-aws/mysql-p3sens/runs/40c3e0db6b8a41b188fc043cc534b012/result.json) [2](../../results/official/2.2-aws/mysql-p3sens/runs/dd0d667ec7b94dbfb836d637c076278c/result.json) [3](../../results/official/2.2-aws/mysql-p3sens/runs/f8e0387a4ff44117ba0a11ae77911a1d/result.json) |
| 2200 yêu cầu/giây, điều tiết, ngưỡng 2000 ms | TPS | 2.034 | 2.034,0 | có | [1](../../results/official/2.2-aws/mysql-p3sens/runs/166b406580174452b43691f3ce5854cf/result.json) [2](../../results/official/2.2-aws/mysql-p3sens/runs/20a9b3b3df8c4b868e4b9d19b2ce5ba2/result.json) [3](../../results/official/2.2-aws/mysql-p3sens/runs/ffa891fe9a1d4b20ba91075f63fbd362/result.json) |
| 2200 yêu cầu/giây, điều tiết, ngưỡng 2000 ms | p99 (ms) | 1.634 | 1.633,9 | có | [1](../../results/official/2.2-aws/mysql-p3sens/runs/166b406580174452b43691f3ce5854cf/result.json) [2](../../results/official/2.2-aws/mysql-p3sens/runs/20a9b3b3df8c4b868e4b9d19b2ce5ba2/result.json) [3](../../results/official/2.2-aws/mysql-p3sens/runs/ffa891fe9a1d4b20ba91075f63fbd362/result.json) |

## Bảng 2.4.5

Cơ chế riêng từng hệ, một món, 128 client.

| Cấu hình | Chỉ số | Báo cáo | Tính lại | Khớp | Lượt đo gốc |
| --- | --- | ---: | ---: | :---: | --- |
| MySQL, legacy | TPS | 375 | 375,0 | có | [1](../../results/official/2.2-aws/mysql/runs/21f1405c9461433eb3806ac788f6103e/result.json) [2](../../results/official/2.2-aws/mysql/runs/a8d4affba31547d6a4c1355f8c405782/result.json) [3](../../results/official/2.2-aws/mysql/runs/b2aa17f22b814bae9e9a5b2a35005f36/result.json) |
| MySQL, stored procedure | TPS | 633 | 633,2 | có | [1](../../results/official/2.2-aws/mysql/runs/1735b65a073d4db896fbf6fe5f850e66/result.json) [2](../../results/official/2.2-aws/mysql/runs/25513ffdfceb416482ecd64102a85a4c/result.json) [3](../../results/official/2.2-aws/mysql/runs/395b4d1897e1462a87adf7496459b346/result.json) |
| MySQL, NOWAIT | TPS | 644 | 644,3 | có | [1](../../results/official/2.2-aws/mysql/runs/659ab082ff6b41db8991dec4b8b169bc/result.json) [2](../../results/official/2.2-aws/mysql/runs/7c6deec5490f4a9184e1a46d89cd8fa1/result.json) [3](../../results/official/2.2-aws/mysql/runs/9a717a80dac64b1eb7ac28039f7cff1a/result.json) |
| MySQL, khóa theo thứ tự i_id | TPS | 379 | 378,9 | có | [1](../../results/official/2.2-aws/mysql/runs/5ce33f183dd54ed8864b3e0ce8209298/result.json) [2](../../results/official/2.2-aws/mysql/runs/a1408b26585b400985ba12ab0e75bdc3/result.json) [3](../../results/official/2.2-aws/mysql/runs/dc651dcaf11e48509b40ae54e9a7e968/result.json) |
| MongoDB giao dịch | TPS | 845 | 845,1 | có | [1](../../results/official/2.2-aws/mongo/runs/811483400b964cd3a0909ad0554d1615/result.json) [2](../../results/official/2.2-aws/mongo/runs/afe027bfef144e8bb3e95c9cc26514d8/result.json) [3](../../results/official/2.2-aws/mongo/runs/b0da14e217de4353a1df4d2f08b3e899/result.json) |
| MongoDB nhúng | TPS | 8.354 | 8.354,0 | có | [1](../../results/official/2.2-aws/mongo/runs/4dedd65c299f46c183c69fac14c16f0d/result.json) [2](../../results/official/2.2-aws/mongo/runs/c53868074d364552aa74aa7ffa372691/result.json) [3](../../results/official/2.2-aws/mongo/runs/ed796346362b48c9baac3d253e0c0873/result.json) |
| TiDB, bi quan | TPS | 250 | 250,3 | có | [1](../../results/official/2.2-aws/tidb3/runs/9540a6c04d304bd5b0dd5709c55d0222/result.json) [2](../../results/official/2.2-aws/tidb3/runs/bc0c5e52290b462d800e7dd4cffe120d/result.json) [3](../../results/official/2.2-aws/tidb3/runs/cdb4a0f12d7440f3801e2c9bcdfe68e0/result.json) |
| TiDB, lạc quan | TPS | 22 | 22,1 | có | [1](../../results/official/2.2-aws/tidb3/runs/64d7d027f130496c9b98ce44ca9a161e/result.json) [2](../../results/official/2.2-aws/tidb3/runs/7a2a06341b1045999010392582502e7f/result.json) [3](../../results/official/2.2-aws/tidb3/runs/f56cc2b42a1244fabb3e62c7349be234/result.json) |

## Bảng 2.4.6

Hết hàng, một món, 8 client.

| Cấu hình | Chỉ số | Báo cáo | Tính lại | Khớp | Lượt đo gốc |
| --- | --- | ---: | ---: | :---: | --- |
| MySQL, trừ có điều kiện | TPS | 718 | 717,6 | có | [1](../../results/official/improve-2026-12/improve-s-mysql/matrix-s-mysql__point-01-s1-cond.json) |
| MongoDB, trừ có điều kiện | TPS | 579 | 579,3 | có | [1](../../results/official/improve-2026-12/improve-s-mongo/matrix-s-mongo__point-01-s1-cond.json) |
| TiDB, trừ có điều kiện | TPS | 376 | 375,6 | có | [1](../../results/official/improve-2026-12/improve-s-tidb/matrix-s-tidb__point-01-s1-cond.json) |
| MySQL, trừ có điều kiện | deadlock của máy chủ | 0 | 0,0 | có | [1](../../results/official/improve-2026-12/improve-s-mysql/matrix-s-mysql__point-01-s1-cond.json) |
| MySQL, 9 slot | TPS | 408 | 407,8 | có | [1](../../results/official/improve-2026-12/improve-s-mysql/matrix-s-mysql__point-02-s2-slots9.json) |
| MongoDB, 9 slot | TPS | 313 | 313,2 | có | [1](../../results/official/improve-2026-12/improve-s-mongo/matrix-s-mongo__point-02-s2-slots9.json) |
| TiDB, 9 slot | TPS | 45 | 44,8 | có | [1](../../results/official/improve-2026-12/improve-s-tidb/matrix-s-tidb__point-02-s2-slots9.json) |
| MySQL, 9 slot | deadlock của máy chủ | 11.338 | 11.338,0 | có | [1](../../results/official/improve-2026-12/improve-s-mysql/matrix-s-mysql__point-02-s2-slots9.json) |
| MySQL, 27 slot | TPS | 153 | 152,8 | có | [1](../../results/official/improve-2026-12/improve-s-mysql/matrix-s-mysql__point-03-s3-slots27.json) |
| MongoDB, 27 slot | TPS | 155 | 155,4 | có | [1](../../results/official/improve-2026-12/improve-s-mongo/matrix-s-mongo__point-03-s3-slots27.json) |
| TiDB, 27 slot | TPS | 14 | 14,3 | có | [1](../../results/official/improve-2026-12/improve-s-tidb/matrix-s-tidb__point-03-s3-slots27.json) |
| MySQL, 27 slot | deadlock của máy chủ | 10.470 | 10.470,0 | có | [1](../../results/official/improve-2026-12/improve-s-mysql/matrix-s-mysql__point-03-s3-slots27.json) |
| MySQL, 9 slot, gộp slot | TPS | 717 | 716,5 | có | [1](../../results/official/improve-2026-12/improve-s-mysql/matrix-s-mysql__point-05-s5-slots9-merge.json) |
| MongoDB, 9 slot, gộp slot | TPS | 580 | 580,3 | có | [1](../../results/official/improve-2026-12/improve-s-mongo/matrix-s-mongo__point-05-s5-slots9-merge.json) |
| TiDB, 9 slot, gộp slot | TPS | 396 | 396,1 | có | [1](../../results/official/improve-2026-12/improve-s-tidb/matrix-s-tidb__point-05-s5-slots9-merge.json) |
| MySQL, 9 slot, gộp slot | deadlock của máy chủ | 0 | 0,0 | có | [1](../../results/official/improve-2026-12/improve-s-mysql/matrix-s-mysql__point-05-s5-slots9-merge.json) |
| MySQL, 9 slot, chặn sớm | TPS | 758 | 757,8 | có | [1](../../results/official/improve-2026-12/improve-s-mysql/matrix-s-mysql__point-04-s4-slots9-early.json) |
| MongoDB, 9 slot, chặn sớm | TPS | 625 | 624,8 | có | [1](../../results/official/improve-2026-12/improve-s-mongo/matrix-s-mongo__point-04-s4-slots9-early.json) |
| TiDB, 9 slot, chặn sớm | TPS | 614 | 613,6 | có | [1](../../results/official/improve-2026-12/improve-s-tidb/matrix-s-tidb__point-04-s4-slots9-early.json) |
| MySQL, 9 slot, chặn sớm | deadlock của máy chủ | 41 | 41,0 | có | [1](../../results/official/improve-2026-12/improve-s-mysql/matrix-s-mysql__point-04-s4-slots9-early.json) |
| MySQL, 9 slot, gộp slot và chặn sớm | TPS | 766 | 765,5 | có | [1](../../results/official/improve-2026-12/improve-s-mysql/matrix-s-mysql__point-06-s6-slots9-both.json) |
| MongoDB, 9 slot, gộp slot và chặn sớm | TPS | 639 | 639,3 | có | [1](../../results/official/improve-2026-12/improve-s-mongo/matrix-s-mongo__point-06-s6-slots9-both.json) |
| TiDB, 9 slot, gộp slot và chặn sớm | TPS | 554 | 553,6 | có | [1](../../results/official/improve-2026-12/improve-s-tidb/matrix-s-tidb__point-06-s6-slots9-both.json) |
| MySQL, 9 slot, gộp slot và chặn sớm | deadlock của máy chủ | 0 | 0,0 | có | [1](../../results/official/improve-2026-12/improve-s-mysql/matrix-s-mysql__point-06-s6-slots9-both.json) |

## Bảng 2.4.7

Điều tiết, tải vòng mở, 256 client.

| Cấu hình | Chỉ số | Báo cáo | Tính lại | Khớp | Lượt đo gốc |
| --- | --- | ---: | ---: | :---: | --- |
| MySQL, 2200 yêu cầu/giây, chia slot | TPS | 2.172 | 2.172,0 | có | [1](../../results/official/improve-2026-12/improve-q-mysql/matrix-q-mysql2__point-01-q-p2-r2200.json) |
| MySQL, 2200 yêu cầu/giây, chia slot | p99 (ms) | 763 | 763,4 | có | [1](../../results/official/improve-2026-12/improve-q-mysql/matrix-q-mysql2__point-01-q-p2-r2200.json) |
| MongoDB, 3100 yêu cầu/giây, chia slot | TPS | 3.100 | 3.099,7 | có | [1](../../results/official/improve-2026-12/improve-qm-mongo/matrix-q-mongo__point-01-q-p2-r3100.json) |
| MongoDB, 3100 yêu cầu/giây, chia slot | p99 (ms) | 64 | 64,1 | có | [1](../../results/official/improve-2026-12/improve-qm-mongo/matrix-q-mongo__point-01-q-p2-r3100.json) |
| MongoDB, 3700 yêu cầu/giây, chia slot | TPS | 3.700 | 3.699,7 | có | [1](../../results/official/improve-2026-12/improve-qm-mongo/matrix-q-mongo__point-05-q-p2-r3700.json) |
| MongoDB, 3700 yêu cầu/giây, chia slot | p99 (ms) | 67 | 66,6 | có | [1](../../results/official/improve-2026-12/improve-qm-mongo/matrix-q-mongo__point-05-q-p2-r3700.json) |
| TiDB, 1500 yêu cầu/giây, chia slot | TPS | 1.500 | 1.499,7 | có | [1](../../results/official/improve-2026-12/improve-q2-tidb/point-05-q-p2-r1500.json) |
| TiDB, 1500 yêu cầu/giây, chia slot | p99 (ms) | 58 | 58,2 | có | [1](../../results/official/improve-2026-12/improve-q2-tidb/point-05-q-p2-r1500.json) |
| TiDB, 1800 yêu cầu/giây, chia slot | TPS | 1.619 | 1.618,8 | có | [1](../../results/official/improve-2026-12/improve-q2-tidb/point-01-q-p2-r1800.json) |
| TiDB, 1800 yêu cầu/giây, chia slot | p99 (ms) | 3.017 | 3.017,4 | có | [1](../../results/official/improve-2026-12/improve-q2-tidb/point-01-q-p2-r1800.json) |
| MySQL, 2200 yêu cầu/giây, điều tiết mặc định | TPS | 1.349 | 1.349,0 | có | [1](../../results/official/improve-2026-12/improve-q-mysql/matrix-q-mysql2__point-02-q-p3-default-r2200.json) |
| MySQL, 2200 yêu cầu/giây, điều tiết mặc định | p99 (ms) | 4.803 | 4.803,5 | có | [1](../../results/official/improve-2026-12/improve-q-mysql/matrix-q-mysql2__point-02-q-p3-default-r2200.json) |
| MongoDB, 3100 yêu cầu/giây, điều tiết mặc định | TPS | 3.100 | 3.099,7 | có | [1](../../results/official/improve-2026-12/improve-qm-mongo/matrix-q-mongo__point-02-q-p3-default-r3100.json) |
| MongoDB, 3100 yêu cầu/giây, điều tiết mặc định | p99 (ms) | 156 | 156,3 | có | [1](../../results/official/improve-2026-12/improve-qm-mongo/matrix-q-mongo__point-02-q-p3-default-r3100.json) |
| MongoDB, 3700 yêu cầu/giây, điều tiết mặc định | TPS | 3.700 | 3.699,7 | có | [1](../../results/official/improve-2026-12/improve-qm-mongo/matrix-q-mongo__point-06-q-p3-default-r3700.json) |
| MongoDB, 3700 yêu cầu/giây, điều tiết mặc định | p99 (ms) | 343 | 343,1 | có | [1](../../results/official/improve-2026-12/improve-qm-mongo/matrix-q-mongo__point-06-q-p3-default-r3700.json) |
| TiDB, 1500 yêu cầu/giây, điều tiết mặc định | TPS | 1.500 | 1.499,7 | có | [1](../../results/official/improve-2026-12/improve-q2-tidb/point-06-q-p3-default-r1500.json) |
| TiDB, 1500 yêu cầu/giây, điều tiết mặc định | p99 (ms) | 74 | 74,1 | có | [1](../../results/official/improve-2026-12/improve-q2-tidb/point-06-q-p3-default-r1500.json) |
| TiDB, 1800 yêu cầu/giây, điều tiết mặc định | TPS | 1.756 | 1.755,6 | có | [1](../../results/official/improve-2026-12/improve-q2-tidb/point-02-q-p3-default-r1800.json) |
| TiDB, 1800 yêu cầu/giây, điều tiết mặc định | p99 (ms) | 1.620 | 1.620,3 | có | [1](../../results/official/improve-2026-12/improve-q2-tidb/point-02-q-p3-default-r1800.json) |
| MySQL, 2200 yêu cầu/giây, điều tiết nhẹ | TPS | 1.684 | 1.684,4 | có | [1](../../results/official/improve-2026-12/improve-q-mysql/matrix-q-mysql2__point-03-q-p3-gentle-r2200.json) |
| MySQL, 2200 yêu cầu/giây, điều tiết nhẹ | p99 (ms) | 3.702 | 3.701,8 | có | [1](../../results/official/improve-2026-12/improve-q-mysql/matrix-q-mysql2__point-03-q-p3-gentle-r2200.json) |
| MongoDB, 3100 yêu cầu/giây, điều tiết nhẹ | TPS | 3.100 | 3.099,9 | có | [1](../../results/official/improve-2026-12/improve-qm-mongo/matrix-q-mongo__point-03-q-p3-gentle-r3100.json) |
| MongoDB, 3100 yêu cầu/giây, điều tiết nhẹ | p99 (ms) | 145 | 144,8 | có | [1](../../results/official/improve-2026-12/improve-qm-mongo/matrix-q-mongo__point-03-q-p3-gentle-r3100.json) |
| MongoDB, 3700 yêu cầu/giây, điều tiết nhẹ | TPS | 3.700 | 3.699,7 | có | [1](../../results/official/improve-2026-12/improve-qm-mongo/matrix-q-mongo__point-07-q-p3-gentle-r3700.json) |
| MongoDB, 3700 yêu cầu/giây, điều tiết nhẹ | p99 (ms) | 81 | 81,3 | có | [1](../../results/official/improve-2026-12/improve-qm-mongo/matrix-q-mongo__point-07-q-p3-gentle-r3700.json) |
| TiDB, 1500 yêu cầu/giây, điều tiết nhẹ | TPS | 1.499 | 1.499,5 | có | [1](../../results/official/improve-2026-12/improve-q2-tidb/point-07-q-p3-gentle-r1500.json) |
| TiDB, 1500 yêu cầu/giây, điều tiết nhẹ | p99 (ms) | 86 | 85,5 | có | [1](../../results/official/improve-2026-12/improve-q2-tidb/point-07-q-p3-gentle-r1500.json) |
| TiDB, 1800 yêu cầu/giây, điều tiết nhẹ | TPS | 1.794 | 1.793,8 | có | [1](../../results/official/improve-2026-12/improve-q2-tidb/point-03-q-p3-gentle-r1800.json) |
| TiDB, 1800 yêu cầu/giây, điều tiết nhẹ | p99 (ms) | 1.444 | 1.443,6 | có | [1](../../results/official/improve-2026-12/improve-q2-tidb/point-03-q-p3-gentle-r1800.json) |
| MySQL, 2200 yêu cầu/giây, điều tiết nhẹ và sàn 16 | TPS | 1.750 | 1.750,4 | có | [1](../../results/official/improve-2026-12/improve-q-mysql/matrix-q-mysql2__point-04-q-p3-gentle-floor16-r2200.json) |
| MySQL, 2200 yêu cầu/giây, điều tiết nhẹ và sàn 16 | p99 (ms) | 2.773 | 2.773,1 | có | [1](../../results/official/improve-2026-12/improve-q-mysql/matrix-q-mysql2__point-04-q-p3-gentle-floor16-r2200.json) |
| MongoDB, 3100 yêu cầu/giây, điều tiết nhẹ và sàn 16 | TPS | 3.100 | 3.099,9 | có | [1](../../results/official/improve-2026-12/improve-qm-mongo/matrix-q-mongo__point-04-q-p3-gentle-floor16-r3100.json) |
| MongoDB, 3100 yêu cầu/giây, điều tiết nhẹ và sàn 16 | p99 (ms) | 49 | 49,2 | có | [1](../../results/official/improve-2026-12/improve-qm-mongo/matrix-q-mongo__point-04-q-p3-gentle-floor16-r3100.json) |
| MongoDB, 3700 yêu cầu/giây, điều tiết nhẹ và sàn 16 | TPS | 3.700 | 3.699,7 | có | [1](../../results/official/improve-2026-12/improve-qm-mongo/matrix-q-mongo__point-08-q-p3-gentle-floor16-r3700.json) |
| MongoDB, 3700 yêu cầu/giây, điều tiết nhẹ và sàn 16 | p99 (ms) | 52 | 51,9 | có | [1](../../results/official/improve-2026-12/improve-qm-mongo/matrix-q-mongo__point-08-q-p3-gentle-floor16-r3700.json) |
| TiDB, 1500 yêu cầu/giây, điều tiết nhẹ và sàn 16 | TPS | 1.500 | 1.499,8 | có | [1](../../results/official/improve-2026-12/improve-q2-tidb/point-08-q-p3-gentle-floor16-r1500.json) |
| TiDB, 1500 yêu cầu/giây, điều tiết nhẹ và sàn 16 | p99 (ms) | 215 | 215,1 | có | [1](../../results/official/improve-2026-12/improve-q2-tidb/point-08-q-p3-gentle-floor16-r1500.json) |
| TiDB, 1800 yêu cầu/giây, điều tiết nhẹ và sàn 16 | TPS | 1.800 | 1.799,7 | có | [1](../../results/official/improve-2026-12/improve-q2-tidb/point-04-q-p3-gentle-floor16-r1800.json) |
| TiDB, 1800 yêu cầu/giây, điều tiết nhẹ và sàn 16 | p99 (ms) | 186 | 185,9 | có | [1](../../results/official/improve-2026-12/improve-q2-tidb/point-04-q-p3-gentle-floor16-r1800.json) |

## Bảng 2.4.8

Tồn nhỏ trên 10 kho, 64 client.

| Cấu hình | Chỉ số | Báo cáo | Tính lại | Khớp | Lượt đo gốc |
| --- | --- | ---: | ---: | :---: | --- |
| MySQL, trừ có điều kiện, đơn một kho | TPS | 1.165 | 1.165,1 | có | [1](../../results/official/improve-2026-12/improve-w-mysql/point-01-w1-cond.json) |
| MongoDB, trừ có điều kiện, đơn một kho | TPS | 2.858 | 2.858,3 | có | [1](../../results/official/improve-2026-12/improve-w-mongo/point-01-w1-cond.json) |
| TiDB, trừ có điều kiện, đơn một kho | TPS | 2.323 | 2.323,2 | có | [1](../../results/official/improve-2026-12/improve-w-tidb/point-01-w1-cond.json) |
| MySQL, 9 slot | TPS | 1.146 | 1.145,9 | có | [1](../../results/official/improve-2026-12/improve-w-mysql/point-02-w2-slots9.json) |
| MongoDB, 9 slot | TPS | 2.489 | 2.488,8 | có | [1](../../results/official/improve-2026-12/improve-w-mongo/point-02-w2-slots9.json) |
| TiDB, 9 slot | TPS | 1.833 | 1.832,8 | có | [1](../../results/official/improve-2026-12/improve-w-tidb/point-02-w2-slots9.json) |
| MySQL, 9 slot, gộp slot và chặn sớm | TPS | 1.161 | 1.160,9 | có | [1](../../results/official/improve-2026-12/improve-w-mysql/point-03-w3-slots9-both.json) |
| MongoDB, 9 slot, gộp slot và chặn sớm | TPS | 2.728 | 2.727,6 | có | [1](../../results/official/improve-2026-12/improve-w-mongo/point-03-w3-slots9-both.json) |
| TiDB, 9 slot, gộp slot và chặn sớm | TPS | 2.143 | 2.142,8 | có | [1](../../results/official/improve-2026-12/improve-w-tidb/point-03-w3-slots9-both.json) |
| MySQL, trừ có điều kiện, đơn 1 đến 3 kho | TPS | 1.078 | 1.077,7 | có | [1](../../results/official/improve-2026-12/improve-w-mysql/point-04-w4-cross-cond.json) |
| MongoDB, trừ có điều kiện, đơn 1 đến 3 kho | TPS | 2.611 | 2.610,7 | có | [1](../../results/official/improve-2026-12/improve-w-mongo/point-04-w4-cross-cond.json) |
| TiDB, trừ có điều kiện, đơn 1 đến 3 kho | TPS | 2.209 | 2.208,8 | có | [1](../../results/official/improve-2026-12/improve-w-tidb/point-04-w4-cross-cond.json) |
| MySQL, 9 slot, đơn 1 đến 3 kho | TPS | 1.031 | 1.030,8 | có | [1](../../results/official/improve-2026-12/improve-w-mysql/point-05-w5-cross-slots9.json) |
| MongoDB, 9 slot, đơn 1 đến 3 kho | TPS | 2.332 | 2.331,8 | có | [1](../../results/official/improve-2026-12/improve-w-mongo/point-05-w5-cross-slots9.json) |
| TiDB, 9 slot, đơn 1 đến 3 kho | TPS | 1.533 | 1.532,9 | có | [1](../../results/official/improve-2026-12/improve-w-tidb/point-05-w5-cross-slots9.json) |
| MySQL, 9 slot, gộp slot và chặn sớm, đơn 1 đến 3 kho | TPS | 1.054 | 1.053,6 | có | [1](../../results/official/improve-2026-12/improve-w-mysql/point-06-w6-cross-both.json) |
| MongoDB, 9 slot, gộp slot và chặn sớm, đơn 1 đến 3 kho | TPS | 2.517 | 2.516,9 | có | [1](../../results/official/improve-2026-12/improve-w-mongo/point-06-w6-cross-both.json) |
| TiDB, 9 slot, gộp slot và chặn sớm, đơn 1 đến 3 kho | TPS | 1.869 | 1.869,1 | có | [1](../../results/official/improve-2026-12/improve-w-tidb/point-06-w6-cross-both.json) |

## Bảng 2.4.9

Tăng client khi còn hàng, θ = 0,9.

| Cấu hình | Chỉ số | Báo cáo | Tính lại | Khớp | Lượt đo gốc |
| --- | --- | ---: | ---: | :---: | --- |
| MySQL, 256 client, trừ có điều kiện | TPS | 1.099 | 1.098,8 | có | [1](../../results/official/improve-2026-12/scale-c-mysql/point-01-c256-cond.json) |
| MySQL, 256 client, 9 slot | TPS | 1.772 | 1.772,3 | có | [1](../../results/official/improve-2026-12/scale-c-mysql/point-02-c256-slots9.json) |
| MySQL, 256 client, 9 slot, điều tiết mặc định | TPS | 1.184 | 1.184,0 | có | [1](../../results/official/improve-2026-12/scale-c-mysql/point-03-c256-p3.json) |
| MySQL, 256 client, 9 slot, điều tiết nhẹ | TPS | 1.629 | 1.628,8 | có | [1](../../results/official/improve-2026-12/scale-c-mysql/point-04-c256-p3-gentle.json) |
| MySQL, 512 client, trừ có điều kiện | TPS | 1.084 | 1.083,7 | có | [1](../../results/official/improve-2026-12/scale-c-mysql/point-05-c512-cond.json) |
| MySQL, 512 client, 9 slot | TPS | 1.799 | 1.798,7 | có | [1](../../results/official/improve-2026-12/scale-c-mysql/point-06-c512-slots9.json) |
| MySQL, 512 client, 9 slot, điều tiết mặc định | TPS | 1.190 | 1.190,2 | có | [1](../../results/official/improve-2026-12/scale-c-mysql/point-07-c512-p3.json) |
| MySQL, 512 client, 9 slot, điều tiết nhẹ | TPS | 1.616 | 1.616,5 | có | [1](../../results/official/improve-2026-12/scale-c-mysql/point-08-c512-p3-gentle.json) |
| MySQL, 1024 client, trừ có điều kiện | TPS | 1.050 | 1.049,8 | có | [1](../../results/official/improve-2026-12/scale-c-mysql/point-09-c1024-cond.json) |
| MySQL, 1024 client, 9 slot | TPS | 1.655 | 1.654,9 | có | [1](../../results/official/improve-2026-12/scale-c-mysql/point-10-c1024-slots9.json) |
| MySQL, 1024 client, 9 slot, điều tiết mặc định | TPS | 1.228 | 1.227,6 | có | [1](../../results/official/improve-2026-12/scale-c-mysql/point-11-c1024-p3.json) |
| MySQL, 1024 client, 9 slot, điều tiết nhẹ | TPS | 1.648 | 1.648,0 | có | [1](../../results/official/improve-2026-12/scale-c-mysql/point-12-c1024-p3-gentle.json) |
| MySQL, 2048 client, trừ có điều kiện | TPS | 1.024 | 1.023,6 | có | [1](../../results/official/improve-2026-12/scale-c-mysql/point-13-c2048-cond.json) |
| MySQL, 2048 client, 9 slot | TPS | 1.563 | 1.563,2 | có | [1](../../results/official/improve-2026-12/scale-c-mysql/point-14-c2048-slots9.json) |
| MySQL, 2048 client, 9 slot, điều tiết mặc định | TPS | 1.255 | 1.255,0 | có | [1](../../results/official/improve-2026-12/scale-c-mysql/point-15-c2048-p3.json) |
| MySQL, 2048 client, 9 slot, điều tiết nhẹ | TPS | 1.711 | 1.710,9 | có | [1](../../results/official/improve-2026-12/scale-c-mysql/point-16-c2048-p3-gentle.json) |
| MongoDB, 256 client, trừ có điều kiện | TPS | 3.276 | 3.276,2 | có | [1](../../results/official/improve-2026-12/scale-c-mongo/point-01-c256-cond.json) |
| MongoDB, 256 client, 9 slot | TPS | 4.166 | 4.165,5 | có | [1](../../results/official/improve-2026-12/scale-c-mongo/point-02-c256-slots9.json) |
| MongoDB, 256 client, 9 slot, điều tiết mặc định | TPS | 3.875 | 3.875,1 | có | [1](../../results/official/improve-2026-12/scale-c-mongo/point-03-c256-p3.json) |
| MongoDB, 256 client, 9 slot, điều tiết nhẹ | TPS | 4.114 | 4.114,0 | có | [1](../../results/official/improve-2026-12/scale-c-mongo/point-04-c256-p3-gentle.json) |
| MongoDB, 512 client, trừ có điều kiện | TPS | 4.035 | 4.035,1 | có | [1](../../results/official/improve-2026-12/scale-c-mongo/point-05-c512-cond.json) |
| MongoDB, 512 client, 9 slot | TPS | 5.110 | 5.110,4 | có | [1](../../results/official/improve-2026-12/scale-c-mongo/point-06-c512-slots9.json) |
| MongoDB, 512 client, 9 slot, điều tiết mặc định | TPS | 4.414 | 4.414,2 | có | [1](../../results/official/improve-2026-12/scale-c-mongo/point-07-c512-p3.json) |
| MongoDB, 512 client, 9 slot, điều tiết nhẹ | TPS | 4.736 | 4.736,4 | có | [1](../../results/official/improve-2026-12/scale-c-mongo/point-08-c512-p3-gentle.json) |
| MongoDB, 1024 client, trừ có điều kiện | TPS | 3.109 | 3.108,6 | có | [1](../../results/official/improve-2026-12/scale-c-mongo/point-09-c1024-cond.json) |
| MongoDB, 1024 client, 9 slot | TPS | 3.960 | 3.960,0 | có | [1](../../results/official/improve-2026-12/scale-c-mongo/point-10-c1024-slots9.json) |
| MongoDB, 1024 client, 9 slot, điều tiết mặc định | TPS | 4.498 | 4.498,3 | có | [1](../../results/official/improve-2026-12/scale-c-mongo/point-11-c1024-p3.json) |
| MongoDB, 1024 client, 9 slot, điều tiết nhẹ | TPS | 4.888 | 4.888,0 | có | [1](../../results/official/improve-2026-12/scale-c-mongo/point-12-c1024-p3-gentle.json) |
| TiDB, 256 client, trừ có điều kiện | TPS | 447 | 447,1 | có | [1](../../results/official/improve-2026-12/scale-c-tidb/point-01-c256-cond.json) |
| TiDB, 256 client, 9 slot | TPS | 1.521 | 1.521,4 | có | [1](../../results/official/improve-2026-12/scale-c-tidb/point-02-c256-slots9.json) |
| TiDB, 256 client, 9 slot, điều tiết mặc định | TPS | 1.818 | 1.818,1 | có | [1](../../results/official/improve-2026-12/scale-c-tidb/point-03-c256-p3.json) |
| TiDB, 256 client, 9 slot, điều tiết nhẹ | TPS | 1.844 | 1.843,8 | có | [1](../../results/official/improve-2026-12/scale-c-tidb/point-04-c256-p3-gentle.json) |
| TiDB, 512 client, trừ có điều kiện | TPS | 380 | 379,6 | có | [1](../../results/official/improve-2026-12/scale-c-tidb/point-05-c512-cond.json) |
| TiDB, 512 client, 9 slot | TPS | 983 | 982,8 | có | [1](../../results/official/improve-2026-12/scale-c-tidb/point-06-c512-slots9.json) |
| TiDB, 512 client, 9 slot, điều tiết mặc định | TPS | 2.399 | 2.398,9 | có | [1](../../results/official/improve-2026-12/scale-c-tidb/point-07-c512-p3.json) |
| TiDB, 512 client, 9 slot, điều tiết nhẹ | TPS | 2.200 | 2.200,3 | có | [1](../../results/official/improve-2026-12/scale-c-tidb/point-08-c512-p3-gentle.json) |
| TiDB, 1024 client, trừ có điều kiện | TPS | 324 | 323,9 | có | [1](../../results/official/improve-2026-12/scale-c-tidb/point-09-c1024-cond.json) |
| TiDB, 1024 client, 9 slot | TPS | 620 | 620,1 | có | [1](../../results/official/improve-2026-12/scale-c-tidb/point-10-c1024-slots9.json) |
| TiDB, 1024 client, 9 slot, điều tiết mặc định | TPS | 2.400 | 2.399,6 | có | [1](../../results/official/improve-2026-12/scale-c-tidb/point-11-c1024-p3.json) |
| TiDB, 1024 client, 9 slot, điều tiết nhẹ | TPS | 2.442 | 2.442,2 | có | [1](../../results/official/improve-2026-12/scale-c-tidb/point-12-c1024-p3-gentle.json) |
| TiDB, 2048 client, trừ có điều kiện | TPS | 276 | 276,5 | có | [1](../../results/official/improve-2026-12/scale-c-tidb/point-13-c2048-cond.json) |
| TiDB, 2048 client, 9 slot | TPS | 541 | 541,0 | có | [1](../../results/official/improve-2026-12/scale-c-tidb/point-14-c2048-slots9.json) |
| TiDB, 2048 client, 9 slot, điều tiết mặc định | TPS | 2.080 | 2.080,1 | có | [1](../../results/official/improve-2026-12/scale-c-tidb/point-15-c2048-p3.json) |
| TiDB, 2048 client, 9 slot, điều tiết nhẹ | TPS | 1.627 | 1.627,1 | có | [1](../../results/official/improve-2026-12/scale-c-tidb/point-16-c2048-p3-gentle.json) |

## Bảng 2.4.10

Tăng client khi hết hàng, một món.

| Cấu hình | Chỉ số | Báo cáo | Tính lại | Khớp | Lượt đo gốc |
| --- | --- | ---: | ---: | :---: | --- |
| MySQL, 512 client, trừ có điều kiện | lượt từ chối mỗi giây | 2.678 | 2.678,3 | có | [1](../../results/official/improve-2026-12/scale-cs-mysql/point-01-cs512-cond.json) |
| MySQL, 512 client, 9 slot | lượt từ chối mỗi giây | 155 | 155,4 | có | [1](../../results/official/improve-2026-12/scale-cs-mysql/point-02-cs512-slots9.json) |
| MySQL, 512 client, 9 slot, gộp slot và chặn sớm | lượt từ chối mỗi giây | 5.537 | 5.537,1 | có | [1](../../results/official/improve-2026-12/scale-cs-mysql/point-03-cs512-slots9-both.json) |
| MySQL, 1024 client, trừ có điều kiện | lượt từ chối mỗi giây | 2.541 | 2.541,4 | có | [1](../../results/official/improve-2026-12/scale-cs-mysql/point-04-cs1024-cond.json) |
| MySQL, 1024 client, 9 slot | lượt từ chối mỗi giây | 117 | 117,2 | có | [1](../../results/official/improve-2026-12/scale-cs-mysql/point-05-cs1024-slots9.json) |
| MySQL, 1024 client, 9 slot, gộp slot và chặn sớm | lượt từ chối mỗi giây | 3.598 | 3.598,1 | có | [1](../../results/official/improve-2026-12/scale-cs-mysql/point-06-cs1024-slots9-both.json) |
| MySQL, 2048 client, trừ có điều kiện | lượt từ chối mỗi giây | 1.725 | 1.725,1 | có | [1](../../results/official/improve-2026-12/scale-cs-mysql/point-07-cs2048-cond.json) |
| MySQL, 2048 client, 9 slot | lượt từ chối mỗi giây | 68 | 67,8 | có | [1](../../results/official/improve-2026-12/scale-cs-mysql/point-08-cs2048-slots9.json) |
| MySQL, 2048 client, 9 slot, gộp slot và chặn sớm | lượt từ chối mỗi giây | 1.003 | 1.002,9 | có | [1](../../results/official/improve-2026-12/scale-cs-mysql/point-09-cs2048-slots9-both.json) |
| MongoDB, 512 client, trừ có điều kiện | lượt từ chối mỗi giây | 7.059 | 7.059,0 | có | [1](../../results/official/improve-2026-12/scale-cs-mongo/point-01-cs512-cond.json) |
| MongoDB, 512 client, 9 slot | lượt từ chối mỗi giây | 3.868 | 3.868,1 | có | [1](../../results/official/improve-2026-12/scale-cs-mongo/point-02-cs512-slots9.json) |
| MongoDB, 512 client, 9 slot, gộp slot và chặn sớm | lượt từ chối mỗi giây | 7.692 | 7.692,2 | có | [1](../../results/official/improve-2026-12/scale-cs-mongo/point-03-cs512-slots9-both.json) |
| MongoDB, 1024 client, trừ có điều kiện | lượt từ chối mỗi giây | 6.541 | 6.540,9 | có | [1](../../results/official/improve-2026-12/scale-cs-mongo/point-04-cs1024-cond.json) |
| MongoDB, 1024 client, 9 slot | lượt từ chối mỗi giây | 3.699 | 3.699,2 | có | [1](../../results/official/improve-2026-12/scale-cs-mongo/point-05-cs1024-slots9.json) |
| MongoDB, 1024 client, 9 slot, gộp slot và chặn sớm | lượt từ chối mỗi giây | 6.983 | 6.983,4 | có | [1](../../results/official/improve-2026-12/scale-cs-mongo/point-06-cs1024-slots9-both.json) |
| TiDB, 512 client, trừ có điều kiện | lượt từ chối mỗi giây | 358 | 357,9 | có | [1](../../results/official/improve-2026-12/scale-cs-tidb/point-01-cs512-cond.json) |
| TiDB, 512 client, 9 slot | lượt từ chối mỗi giây | 0 | 0,0 | có | [1](../../results/official/improve-2026-12/scale-cs-tidb/point-02-cs512-slots9.json) |
| TiDB, 512 client, 9 slot, gộp slot và chặn sớm | lượt từ chối mỗi giây | 33 | 32,9 | có | [1](../../results/official/improve-2026-12/scale-cs-tidb/point-03-cs512-slots9-both.json) |
| TiDB, 1024 client, trừ có điều kiện | lượt từ chối mỗi giây | 377 | 376,5 | có | [1](../../results/official/improve-2026-12/scale-cs-tidb/point-04-cs1024-cond.json) |
| TiDB, 1024 client, 9 slot | lượt từ chối mỗi giây | 0 | 0,0 | có | [1](../../results/official/improve-2026-12/scale-cs-tidb/point-05-cs1024-slots9.json) |
| TiDB, 1024 client, 9 slot, gộp slot và chặn sớm | lượt từ chối mỗi giây | 14 | 14,3 | có | [1](../../results/official/improve-2026-12/scale-cs-tidb/point-06-cs1024-slots9-both.json) |
| TiDB, 2048 client, trừ có điều kiện | lượt từ chối mỗi giây | 347 | 347,4 | có | [1](../../results/official/improve-2026-12/scale-cs-tidb/point-07-cs2048-cond.json) |
| TiDB, 2048 client, 9 slot | lượt từ chối mỗi giây | 0 | 0,0 | có | [1](../../results/official/improve-2026-12/scale-cs-tidb/point-08-cs2048-slots9.json) |
| TiDB, 2048 client, 9 slot, gộp slot và chặn sớm | lượt từ chối mỗi giây | 10 | 10,0 | có | [1](../../results/official/improve-2026-12/scale-cs-tidb/point-09-cs2048-slots9-both.json) |

## Bảng 2.4.11

Tăng client khi còn hàng, một món.

| Cấu hình | Chỉ số | Báo cáo | Tính lại | Khớp | Lượt đo gốc |
| --- | --- | ---: | ---: | :---: | --- |
| MySQL, 64 client, trừ có điều kiện | đơn thành công mỗi giây | 195 | 195,3 | có | [1](../../results/official/improve-2026-12/one-c-mysql/point-01-c64-cond.json) |
| MySQL, 64 client, 9 slot | đơn thành công mỗi giây | 846 | 846,4 | có | [1](../../results/official/improve-2026-12/one-c-mysql/point-02-c64-slots9.json) |
| MySQL, 64 client, 9 slot, điều tiết mặc định | đơn thành công mỗi giây | 820 | 820,3 | có | [1](../../results/official/improve-2026-12/one-c-mysql/point-03-c64-p3.json) |
| MySQL, 64 client, 9 slot, điều tiết nhẹ | đơn thành công mỗi giây | 838 | 838,1 | có | [1](../../results/official/improve-2026-12/one-c-mysql/point-04-c64-p3-gentle.json) |
| MySQL, 256 client, trừ có điều kiện | đơn thành công mỗi giây | 183 | 182,9 | có | [1](../../results/official/improve-2026-12/one-c-mysql/point-05-c256-cond.json) |
| MySQL, 256 client, 9 slot | đơn thành công mỗi giây | 873 | 873,0 | có | [1](../../results/official/improve-2026-12/one-c-mysql/point-06-c256-slots9.json) |
| MySQL, 256 client, 9 slot, điều tiết mặc định | đơn thành công mỗi giây | 791 | 791,0 | có | [1](../../results/official/improve-2026-12/one-c-mysql/point-07-c256-p3.json) |
| MySQL, 256 client, 9 slot, điều tiết nhẹ | đơn thành công mỗi giây | 819 | 819,1 | có | [1](../../results/official/improve-2026-12/one-c-mysql/point-08-c256-p3-gentle.json) |
| MySQL, 512 client, trừ có điều kiện | đơn thành công mỗi giây | 181 | 181,1 | có | [1](../../results/official/improve-2026-12/one-c-mysql/point-09-c512-cond.json) |
| MySQL, 512 client, 9 slot | đơn thành công mỗi giây | 911 | 911,4 | có | [1](../../results/official/improve-2026-12/one-c-mysql/point-10-c512-slots9.json) |
| MySQL, 512 client, 9 slot, điều tiết mặc định | đơn thành công mỗi giây | 806 | 806,5 | có | [1](../../results/official/improve-2026-12/one-c-mysql/point-11-c512-p3.json) |
| MySQL, 512 client, 9 slot, điều tiết nhẹ | đơn thành công mỗi giây | 841 | 840,9 | có | [1](../../results/official/improve-2026-12/one-c-mysql/point-12-c512-p3-gentle.json) |
| MySQL, 1024 client, trừ có điều kiện | đơn thành công mỗi giây | 174 | 173,8 | có | [1](../../results/official/improve-2026-12/one-c-mysql/point-13-c1024-cond.json) |
| MySQL, 1024 client, 9 slot | đơn thành công mỗi giây | 883 | 883,3 | có | [1](../../results/official/improve-2026-12/one-c-mysql/point-14-c1024-slots9.json) |
| MySQL, 1024 client, 9 slot, điều tiết mặc định | đơn thành công mỗi giây | 820 | 819,8 | có | [1](../../results/official/improve-2026-12/one-c-mysql/point-15-c1024-p3.json) |
| MySQL, 1024 client, 9 slot, điều tiết nhẹ | đơn thành công mỗi giây | 854 | 854,3 | có | [1](../../results/official/improve-2026-12/one-c-mysql/point-16-c1024-p3-gentle.json) |
| MySQL, 2048 client, trừ có điều kiện | đơn thành công mỗi giây | 164 | 163,7 | có | [1](../../results/official/improve-2026-12/one-c-mysql/point-17-c2048-cond.json) |
| MySQL, 2048 client, 9 slot | đơn thành công mỗi giây | 863 | 863,1 | có | [1](../../results/official/improve-2026-12/one-c-mysql/point-18-c2048-slots9.json) |
| MySQL, 2048 client, 9 slot, điều tiết mặc định | đơn thành công mỗi giây | 809 | 808,5 | có | [1](../../results/official/improve-2026-12/one-c-mysql/point-19-c2048-p3.json) |
| MySQL, 2048 client, 9 slot, điều tiết nhẹ | đơn thành công mỗi giây | 847 | 847,4 | có | [1](../../results/official/improve-2026-12/one-c-mysql/point-20-c2048-p3-gentle.json) |
| MongoDB, 64 client, trừ có điều kiện | đơn thành công mỗi giây | 286 | 286,4 | có | [1](../../results/official/improve-2026-12/one-c-mongo/point-01-c64-cond.json) |
| MongoDB, 64 client, 9 slot | đơn thành công mỗi giây | 839 | 838,9 | có | [1](../../results/official/improve-2026-12/one-c-mongo/point-02-c64-slots9.json) |
| MongoDB, 64 client, 9 slot, điều tiết mặc định | đơn thành công mỗi giây | 435 | 434,6 | có | [1](../../results/official/improve-2026-12/one-c-mongo/point-03-c64-p3.json) |
| MongoDB, 64 client, 9 slot, điều tiết nhẹ | đơn thành công mỗi giây | 862 | 862,5 | có | [1](../../results/official/improve-2026-12/one-c-mongo/point-04-c64-p3-gentle.json) |
| MongoDB, 256 client, trừ có điều kiện | đơn thành công mỗi giây | 284 | 284,1 | có | [1](../../results/official/improve-2026-12/one-c-mongo/point-05-c256-cond.json) |
| MongoDB, 256 client, 9 slot | đơn thành công mỗi giây | 1.324 | 1.324,4 | có | [1](../../results/official/improve-2026-12/one-c-mongo/point-06-c256-slots9.json) |
| MongoDB, 256 client, 9 slot, điều tiết mặc định | đơn thành công mỗi giây | 431 | 430,8 | có | [1](../../results/official/improve-2026-12/one-c-mongo/point-07-c256-p3.json) |
| MongoDB, 256 client, 9 slot, điều tiết nhẹ | đơn thành công mỗi giây | 1.061 | 1.061,2 | có | [1](../../results/official/improve-2026-12/one-c-mongo/point-08-c256-p3-gentle.json) |
| MongoDB, 512 client, trừ có điều kiện | đơn thành công mỗi giây | 193 | 192,6 | có | [1](../../results/official/improve-2026-12/one-c-mongo/point-09-c512-cond.json) |
| MongoDB, 512 client, 9 slot | đơn thành công mỗi giây | 937 | 937,4 | có | [1](../../results/official/improve-2026-12/one-c-mongo/point-10-c512-slots9.json) |
| MongoDB, 512 client, 9 slot, điều tiết mặc định | đơn thành công mỗi giây | 440 | 440,2 | có | [1](../../results/official/improve-2026-12/one-c-mongo/point-11-c512-p3.json) |
| MongoDB, 512 client, 9 slot, điều tiết nhẹ | đơn thành công mỗi giây | 1.068 | 1.067,5 | có | [1](../../results/official/improve-2026-12/one-c-mongo/point-12-c512-p3-gentle.json) |
| MongoDB, 1024 client, trừ có điều kiện | đơn thành công mỗi giây | 21 | 21,4 | có | [1](../../results/official/improve-2026-12/one-c-mongo/point-13-c1024-cond.json) |
| MongoDB, 1024 client, 9 slot | đơn thành công mỗi giây | 163 | 162,6 | có | [1](../../results/official/improve-2026-12/one-c-mongo/point-14-c1024-slots9.json) |
| MongoDB, 1024 client, 9 slot, điều tiết mặc định | đơn thành công mỗi giây | 433 | 433,0 | có | [1](../../results/official/improve-2026-12/one-c-mongo/point-15-c1024-p3.json) |
| MongoDB, 1024 client, 9 slot, điều tiết nhẹ | đơn thành công mỗi giây | 1.037 | 1.037,1 | có | [1](../../results/official/improve-2026-12/one-c-mongo/point-16-c1024-p3-gentle.json) |
| TiDB, 64 client, trừ có điều kiện | đơn thành công mỗi giây | 118 | 117,8 | có | [1](../../results/official/improve-2026-12/one-c-tidb/point-01-c64-cond.json) |
| TiDB, 64 client, 9 slot | đơn thành công mỗi giây | 579 | 578,6 | có | [1](../../results/official/improve-2026-12/one-c-tidb/point-02-c64-slots9.json) |
| TiDB, 64 client, 9 slot, điều tiết mặc định | đơn thành công mỗi giây | 449 | 449,1 | có | [1](../../results/official/improve-2026-12/one-c-tidb/point-03-c64-p3.json) |
| TiDB, 64 client, 9 slot, điều tiết nhẹ | đơn thành công mỗi giây | 519 | 519,4 | có | [1](../../results/official/improve-2026-12/one-c-tidb/point-04-c64-p3-gentle.json) |
| TiDB, 256 client, trừ có điều kiện | đơn thành công mỗi giây | 112 | 112,4 | có | [1](../../results/official/improve-2026-12/one-c-tidb/point-05-c256-cond.json) |
| TiDB, 256 client, 9 slot | đơn thành công mỗi giây | 590 | 590,1 | có | [1](../../results/official/improve-2026-12/one-c-tidb/point-06-c256-slots9.json) |
| TiDB, 256 client, 9 slot, điều tiết mặc định | đơn thành công mỗi giây | 536 | 536,0 | có | [1](../../results/official/improve-2026-12/one-c-tidb/point-07-c256-p3.json) |
| TiDB, 256 client, 9 slot, điều tiết nhẹ | đơn thành công mỗi giây | 557 | 557,5 | có | [1](../../results/official/improve-2026-12/one-c-tidb/point-08-c256-p3-gentle.json) |
| TiDB, 512 client, trừ có điều kiện | đơn thành công mỗi giây | 108 | 107,5 | có | [1](../../results/official/improve-2026-12/one-c-tidb/point-09-c512-cond.json) |
| TiDB, 512 client, 9 slot | đơn thành công mỗi giây | 597 | 596,8 | có | [1](../../results/official/improve-2026-12/one-c-tidb/point-10-c512-slots9.json) |
| TiDB, 512 client, 9 slot, điều tiết mặc định | đơn thành công mỗi giây | 558 | 557,5 | có | [1](../../results/official/improve-2026-12/one-c-tidb/point-11-c512-p3.json) |
| TiDB, 512 client, 9 slot, điều tiết nhẹ | đơn thành công mỗi giây | 571 | 570,7 | có | [1](../../results/official/improve-2026-12/one-c-tidb/point-12-c512-p3-gentle.json) |
| TiDB, 1024 client, trừ có điều kiện | đơn thành công mỗi giây | 116 | 116,3 | có | [1](../../results/official/improve-2026-12/one-c-tidb/point-13-c1024-cond.json) |
| TiDB, 1024 client, 9 slot | đơn thành công mỗi giây | 515 | 514,6 | có | [1](../../results/official/improve-2026-12/one-c-tidb/point-14-c1024-slots9.json) |
| TiDB, 1024 client, 9 slot, điều tiết mặc định | đơn thành công mỗi giây | 576 | 576,4 | có | [1](../../results/official/improve-2026-12/one-c-tidb/point-15-c1024-p3.json) |
| TiDB, 1024 client, 9 slot, điều tiết nhẹ | đơn thành công mỗi giây | 575 | 575,4 | có | [1](../../results/official/improve-2026-12/one-c-tidb/point-16-c1024-p3-gentle.json) |
| TiDB, 2048 client, trừ có điều kiện | đơn thành công mỗi giây | 90 | 90,1 | có | [1](../../results/official/improve-2026-12/one-c-tidb/point-17-c2048-cond.json) |
| TiDB, 2048 client, 9 slot | đơn thành công mỗi giây | 544 | 544,2 | có | [1](../../results/official/improve-2026-12/one-c-tidb/point-18-c2048-slots9.json) |
| TiDB, 2048 client, 9 slot, điều tiết mặc định | đơn thành công mỗi giây | 558 | 558,4 | có | [1](../../results/official/improve-2026-12/one-c-tidb/point-19-c2048-p3.json) |
| TiDB, 2048 client, 9 slot, điều tiết nhẹ | đơn thành công mỗi giây | 588 | 588,4 | có | [1](../../results/official/improve-2026-12/one-c-tidb/point-20-c2048-p3-gentle.json) |

## Bảng 2.4.12

Dò slot không khóa khi hết hàng, một món.

| Cấu hình | Chỉ số | Báo cáo | Tính lại | Khớp | Lượt đo gốc |
| --- | --- | ---: | ---: | :---: | --- |
| MySQL, 8 client, trừ có điều kiện | lượt từ chối mỗi giây | 714 | 713,6 | có | [1](../../results/official/improve-2026-12/probe-p-mysql/point-01-p-out8-cond.json) |
| MySQL, 8 client, 9 slot | lượt từ chối mỗi giây | 398 | 398,1 | có | [1](../../results/official/improve-2026-12/probe-p-mysql/point-02-p-out8-slots9.json) |
| MySQL, 8 client, 9 slot, dò không khóa | lượt từ chối mỗi giây | 571 | 570,9 | có | [1](../../results/official/improve-2026-12/probe-p-mysql/point-03-p-out8-peek.json) |
| MySQL, 8 client, 9 slot, gộp slot và chặn sớm | lượt từ chối mỗi giây | 758 | 758,1 | có | [1](../../results/official/improve-2026-12/probe-p-mysql/point-04-p-out8-both.json) |
| MySQL, 512 client, trừ có điều kiện | lượt từ chối mỗi giây | 2.756 | 2.756,2 | có | [1](../../results/official/improve-2026-12/probe-p-mysql/point-05-p-out512-cond.json) |
| MySQL, 512 client, 9 slot | lượt từ chối mỗi giây | 162 | 162,5 | có | [1](../../results/official/improve-2026-12/probe-p-mysql/point-06-p-out512-slots9.json) |
| MySQL, 512 client, 9 slot, dò không khóa | lượt từ chối mỗi giây | 4.970 | 4.970,0 | có | [1](../../results/official/improve-2026-12/probe-p-mysql/point-07-p-out512-peek.json) |
| MySQL, 512 client, 9 slot, gộp slot và chặn sớm | lượt từ chối mỗi giây | 5.611 | 5.611,1 | có | [1](../../results/official/improve-2026-12/probe-p-mysql/point-08-p-out512-both.json) |
| TiDB, 8 client, trừ có điều kiện | lượt từ chối mỗi giây | 422 | 421,9 | có | [1](../../results/official/improve-2026-12/probe-p-tidb/point-01-p-out8-cond.json) |
| TiDB, 8 client, 9 slot | lượt từ chối mỗi giây | 46 | 45,7 | có | [1](../../results/official/improve-2026-12/probe-p-tidb/point-02-p-out8-slots9.json) |
| TiDB, 8 client, 9 slot, dò không khóa | lượt từ chối mỗi giây | 567 | 566,5 | có | [1](../../results/official/improve-2026-12/probe-p-tidb/point-03-p-out8-peek.json) |
| TiDB, 8 client, 9 slot, gộp slot và chặn sớm | lượt từ chối mỗi giây | 657 | 657,1 | có | [1](../../results/official/improve-2026-12/probe-p-tidb/point-04-p-out8-both.json) |
| TiDB, 512 client, trừ có điều kiện | lượt từ chối mỗi giây | 453 | 452,9 | có | [1](../../results/official/improve-2026-12/probe-p-tidb/point-05-p-out512-cond.json) |
| TiDB, 512 client, 9 slot | lượt từ chối mỗi giây | 0,1 | 0,12 | có | [1](../../results/official/improve-2026-12/probe-p-tidb/point-06-p-out512-slots9.json) |
| TiDB, 512 client, 9 slot, dò không khóa | lượt từ chối mỗi giây | 2.727 | 2.727,3 | có | [1](../../results/official/improve-2026-12/probe-p-tidb/point-07-p-out512-peek.json) |
| TiDB, 512 client, 9 slot, gộp slot và chặn sớm | lượt từ chối mỗi giây | 26 | 26,3 | có | [1](../../results/official/improve-2026-12/probe-p-tidb/point-08-p-out512-both.json) |
