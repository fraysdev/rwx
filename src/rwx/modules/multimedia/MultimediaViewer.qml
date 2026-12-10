import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import QtMultimedia

import Rwx.Base

BaseViewer {
    id: root

    MediaPlayer {
        id: player
        source: root.controller.source

        audioOutput: AudioOutput {}
        videoOutput: videoOutput

        onErrorOccurred: (error, errorString) => console.log("Player error:", errorString)
        onSourceChanged: {
            console.log("Source is now:", source);
            play();
        }
    }

    VideoOutput {
        id: videoOutput
        anchors.fill: parent
        visible: player.hasVideo
    }
}
