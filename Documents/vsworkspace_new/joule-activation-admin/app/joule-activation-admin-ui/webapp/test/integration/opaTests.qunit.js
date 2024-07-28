sap.ui.require(
    [
        'sap/fe/test/JourneyRunner',
        'jouleactivationadminui/test/integration/FirstJourney',
		'jouleactivationadminui/test/integration/pages/RequestsObjectPage'
    ],
    function(JourneyRunner, opaJourney, RequestsObjectPage) {
        'use strict';
        var JourneyRunner = new JourneyRunner({
            // start index.html in web folder
            launchUrl: sap.ui.require.toUrl('jouleactivationadminui') + '/index.html'
        });

       
        JourneyRunner.run(
            {
                pages: { 
					onTheRequestsObjectPage: RequestsObjectPage
                }
            },
            opaJourney.run
        );
    }
);