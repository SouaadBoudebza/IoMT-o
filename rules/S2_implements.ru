PREFIX iomt: <https://w3id.org/iomt-o/>
PREFIX sosa: <http://www.w3.org/ns/sosa/>
PREFIX ssn: <http://www.w3.org/ns/ssn/>
PREFIX obo: <http://purl.obolibrary.org/obo/>
# S2: a sensor implements a service if it observes the service input AND the device hosting
# the sensor uses the same protocol as the service
INSERT { ?ms ssn:implements ?svc } WHERE {
  ?dev a iomt:Connected-Medical-Device ; sosa:hosts ?ms ; iomt:hasProtocol ?protocol .
  ?ms a iomt:Medical-Sensor ; sosa:observes ?prm .
  ?svc a iomt:IoMT-Service ; ssn:hasInput ?prm ; iomt:typeProtocol ?protocol . }
