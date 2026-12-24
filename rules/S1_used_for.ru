PREFIX iomt: <https://w3id.org/iomt-o/>
PREFIX sosa: <http://www.w3.org/ns/sosa/>
PREFIX ssn: <http://www.w3.org/ns/ssn/>
PREFIX obo: <http://purl.obolibrary.org/obo/>
INSERT { ?dev iomt:used_for ?d } WHERE {
  ?dev a iomt:Connected-Medical-Device ; sosa:hosts ?ms . ?ms ssn:implements ?svc .
  ?svc ssn:hasOutput ?mp . ?mp iomt:is_indicator ?d . }
