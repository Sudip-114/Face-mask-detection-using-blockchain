const MaskDetection = artifacts.require("MaskDetection");

module.exports = function (deployer) {
    deployer.deploy(MaskDetection);
};
