# 6.3.3.1 General

Because perceptual rendering generally involves mapping the colours of a source to be well-suited for a 
destination medium (i.e. colour rendering and/or colour re-rendering), it is desirable that the perceptual intent 
PCS reference medium (PRM) and associated viewing conditions be well-defined. Then, the source profile can 
perceptually render from the source to the PRM, and the destination profile can perceptually render from the 
PRM to the destination medium. The PRM, in the PCS, serves as the common intermediate representation.

Well-defined viewing conditions are required because they will affect the appearance of colour content 
represented on the PRM. 
Perceptual rendering remains a proprietary art, due both to the current state of perceptual rendering algorithms, 
and also to the fact that viewer and application specific preferences can affect the nature of a desired 
reproduction (when exact colour matching is not the objective). It is not practical or desirable to specify standard 
perceptual rendering algorithms. Consequently, it is also not practical or desirable to require that perceptual 
rendering intents match an exact perceptual intent reference medium gamut (PRMG). Gamut mapping could be 
applied to clip the results of a perceptual rendering algorithm to a specific target gamut, but that would result in 
a loss of information and invertiblility. Therefore, the reference medium white point, black point, and viewing 
conditions attributes of the PRM are defined precisely, and the PRM gamut is defined to be a fuzzy target that 
can be used as the aim of perceptual rendering transforms, but does not have to be exactly matched.