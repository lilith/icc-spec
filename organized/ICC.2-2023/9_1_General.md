# 9.1 General

The public tags defined by extended ICC profiles conforming to this document are listed in 9.2 in 
alphabetical order. All tags, including private tags, have as their first four bytes a tag signature to identify 
to profile readers what kind of data are contained within a tag. Each entry in 9.2 contains the tag 
signatures that shall be used for that tag, the permitted tag types for each tag (see Clause 10) and a brief 
description of the purpose of each tag. 
These individual tags are used to create all possible profiles. The tag signature indicates only the type of 
data and does not imply anything about the use or purpose for which the data are intended. Clause 8 
specifies the tags that shall be included for each type of profile. Any other tag in 9.2 may be used as an 
optional tag as long as they are not specifically excluded in the definition of a profile class. 
The interpretation of some tags is context dependent. This dependency is described in Table 25 which 
provides a summary of the rendering intent associated with each of the main profile classes and models. 
The term "undefined" means that the use of the tag in that situation is not specified by the ICC. The ICC 
recommends that such tags not be included in profiles. If the tag is present, its use is implementation 
dependent. In general, the BToAxTags represent the inverse operation of the AToBxTags, and DToAxTags 
represent the inverse of AToDxTags.