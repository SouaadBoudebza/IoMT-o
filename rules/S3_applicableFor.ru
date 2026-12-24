PREFIX iomt: <https://w3id.org/iomt-o/>
PREFIX sosa: <http://www.w3.org/ns/sosa/>
PREFIX ssn: <http://www.w3.org/ns/ssn/>
PREFIX obo: <http://purl.obolibrary.org/obo/>
INSERT { ?svc iomt:applicableFor ?d } WHERE {
  ?svc a iomt:IoMT-Service ; ssn:hasOutput ?mp . ?mp iomt:is_indicator ?d . }
