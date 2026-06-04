const retainedBlocks = [];

function createMemoryBlock() {
  return {
    createdAt: new Date().toISOString(),
    payload: "x".repeat(1024 * 256)
  };
}

function retainBlock() {
  retainedBlocks.push(createMemoryBlock());
  return retainedBlocks.length;
}

function resetBlocks() {
  retainedBlocks.length = 0;
  return retainedBlocks.length;
}

function getBlockCount() {
  return retainedBlocks.length;
}

module.exports = {
  getBlockCount,
  resetBlocks,
  retainBlock
};
