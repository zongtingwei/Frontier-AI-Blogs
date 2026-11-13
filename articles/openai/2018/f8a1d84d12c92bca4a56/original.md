# OpenAI Five Model Architecture

Source: https://cdn.openai.com/research-covers/openai-five/network-architecture.pdf

## Page 1

OpenAI Five Model Architecture                                                                                          (06/06/2018)




                                                                                                                                                                                                                                                 Player 5
                                                                                                                                                                                                                                                Player 4
                                                                                                                                                                                                                                              Player 3
                                                                                                                                                                                                                                            Player 2
                                                                                                                                                                                                                                          Player 1



                                                                                                                                                                                                                                                                                               Unit N
                                                                                                                                                                                                                                                                                               …
                                                                                                                                                                                                                                                                                           Unit 2
                                                                                                                                                                                                                                                                                          Unit 1
                                             AbilityNN
                                            Ability                                                                unit stats (health, health over   distance orientation                                         absolute
                                           Ability1N
                                           Pickup                                 Unit Type         attacking/                                                                                                                        animation         Heroes only
                                                                                                                   regen, attack,…) last 12 frames from allied                                                    position
                                                                                                attacked by hero                                                                                                                                                                                                    AbilityNN
                                                                                                                                                                                                                                                                                                                   Ability                                       AbilityNN
                                                                                                                                                                                                                                                                                                                                                                Ability                                     AbilityNN
                                                                                                                                                                                                                                                                                                                                                                                                           Ability
                                                                                                                                                     heroes,                                                                                                                                                      Ability N
                                                                                                                                                                                                                                                                                                                 Modifier 1                                    Ability 1N
                                                                                                                                                                                                                                                                                                                                                               Ability                                    Ability
                                                                                                                                                                                                                                                                                                                                                                                                          Item 1 N
                                                                                                for all allied and
                                                                                  Embedding                                                           enemy                                                                          Embedding
                                                                                                 enemy heroes                                                  cos    sin                                                                                •Buyback Cost, Cooldown
                                  Pickup Type      distance from all team                                                                             heroes
                                                                                                                                                                                                                                                         •Number of deaths
                                                   heroes, present/missing
                                                                                                                                                                                                                                                         •Ability is active, used, or phased            Modifier type        Stats (duration, etc.)   Ability type       Stats (cooldown, etc.)   Item type        Stats (charges, etc.)
                                   Embedding                                                                                                                                                                                                             •Teleport destination, time, ongoing
                                                                                                                                     concat                                                                                                              •Team
                                                                                                                                                                                                                                                         •Level, Max Mana, Magic resist,                Embedding                                     Embedding                                   Embedding

                                                concat                                                                                                                                                                                                    Agility, Intelligence, etc.
                                                                                                                                 FC-relu
                                                                                                                                                                                                                                                                                                                        concat                                       concat                                   concat
                                                FC-relu
                                                                                                                                 FC-relu
                                                                                                                                                                                                                                                                                                                        FC-relu                                      FC-relu                                  FC-relu
                                                FC-relu

                                                                                                                                                                                                                                                                                                                        FC-relu                                      FC-relu                                  FC-relu
                                                 max-pool
                                                                                                                                                                                                                                                                                                                         max-pool                                     max-pool                                 max-pool
         •Allied & enemy glyph cooldown
         •is Night
         •time until creepwave
         •time since enemy courier last
                                                                                                                                                                               concat
          seen
         •time until night
                                                                                                                                                                       es
                                                                                                                                                                                       rals
                                                                                                                                                es
         •courier number of flask, clarity,                                                                                               -Hero                  -He
                                                                                                                                                                     ro                                                 Enem

                                                                                                                                                                                   Neut
                                                                                                                                    N o n                                                            Allie                     y Her
                                                                                                                                  y                           on                                          dH                        oes
                                                                                                                              Enem                                                                             ero
                                                                                                                                                            dN                                                     es
          enchanted mangoes, town                                                                                                                     All
                                                                                                                                                         ie

          portals, magic sticks
         •Total value courier items                                                                 FC-relu                      FC-relu                                          FC-relu                                       FC-relu                               FC-relu

                                                                                                      FC                              FC                                               FC                                           FC                                  FC
nearby terrain 8x8 grid
of height, traversability,
  creep occupancy for                                                                     max-pool         slice 0:64   max-pool             slice 0:64                     max-pool          slice 0:64            max-pool               slice 0:64       max-pool         slice 0:64
   each hero in team




                              concat                                                  Available Actions

                              FC-relu
                                                                                         Embedding

                               LSTM
                                                                             FC               dot                                                    Softmax                     Sample/Argmax                                 Selected Action
                             1024 units

                                                                             FC                                                                      Softmax                     Sample/Argmax                                      Offset X


                                                                             FC                                                                      Softmax                     Sample/Argmax                                      Offset Y


                                                                             FC                                                                      Softmax                     Sample/Argmax                                       Move X


                                                                             FC                                                                      Softmax                     Sample/Argmax                                       Move Y


                                                                             FC                                                                      Softmax                     Sample/Argmax                          Teleport Destination


                                                                             FC                                                                      Softmax                     Sample/Argmax                                            Delay
                                                                                                        Unit Attention Keys

                                                                             FC                                   dot                                Softmax                     Sample/Argmax                                    Target Unit
