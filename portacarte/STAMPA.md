# Portacarte flip-top in TPU – guida di stampa (Bambu Lab A1 mini)

## File (già orientati sul fianco, pronti per Bambu Studio)
| File | Ingombro di stampa (L×P×H) | Volume | Peso TPU |
|---|---|---|---|
| `stl/portacarte_verticale_magsafe_magneti5x2_sul_fianco.stl` (o 4x2) | 90 × 13,9 × 62 mm | 29,3 cm³ | ~35 g |
| `stl/portacarte_orizzontale_magneti5x2_sul_fianco.stl` (o 4x2) | 62 × 13,1 × 93 mm | 27,7 cm³ | ~33 g |

Misure del pezzo: verticale 63 × 90 × 13,9 mm, orizzontale 93 × 62 × 13,1 mm.

## Perché sul fianco (analisi sbalzi)
| Orientamento | Sbalzi critici (>50°) a metà pezzo | Ponte max | Cerniera |
|---|---|---|---|
| In piedi | 540–630 mm² (bordo inclinato del coperchio sospeso sul taglio) | 9 mm | piega TRA gli strati → rischio delaminazione |
| **Sul fianco** | **45–100 mm²** (taglio diventa verticale) | **6 mm** | **piega DENTRO gli strati → robusta** |
| Sdraiato sul retro | >5000 mm² | 45–56 mm (interno, supporti impossibili da togliere) | – |

Gli unici sbalzi rimasti sono i raccordi nei primi ~2 mm sul piatto e il "tetto" interno (ponte 6 mm): **nessun supporto**.

## Impostazioni consigliate
- Filamento: TPU 95A, **essiccato** (50–55 °C, 6–8 h) – riduce i fili tra coperchio e corpo.
- Caricare dal porta-bobina esterno (non AMS lite).
- Profilo base: Generic TPU / Bambu TPU 95A, ugello 0,4, strato 0,2 mm.
- Ugello 225–230 °C, piatto 35–45 °C (texturizzato PEI, pulito con sapone).
- Velocità volumetrica max 3–3,5 mm³/s; parete esterna 25–30 mm/s.
- Pareti: 4 perimetri (tutto il pezzo diventa solido, niente infill).
- **Brim 8 mm** (soprattutto per l'orizzontale, alta 93 mm). Nessun supporto.
- Cucitura (seam): allineata, sul lato inferiore del portacarte – non sul fronte né sulla cerniera.
- Tempo stimato: ~3–4 h.

## Dopo la stampa
1. Aprire il coperchio piegando la cerniera un paio di volte; rompere eventuali fili nella fessura.
2. Magneti 5×2 (o 4×2): 2 nel coperchio, 2 nel colletto, a pressione nelle sedi (profonde 2,05 mm → restano a filo, non sporgono). Verificare la polarità **prima** della seconda coppia. Goccia di cianoacrilica opzionale.
3. MagSafe (solo verticale): incasso a disco pieno Ø56,6 × 1,0 mm sul retro. Va bene per qualsiasi anello adesivo con diametro esterno fino a 56 mm (anello Apple di riferimento ~54,1/46 mm; aftermarket 54–56 mm, spessore 0,3–1 mm). Gli anelli da 57 mm non entrano.

## Parametri (model4.py)
Magnete `mag_d`/`mag_h`, gioco `clr` (0,4), fessura `cut_gap` (0,4), cerniera `hinge_t` (1,0), spazio carte `card_space` (6,5).
