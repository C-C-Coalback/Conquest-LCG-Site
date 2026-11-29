async def jaricho_commit(self, name, game_update_string, primary_player, secondary_player, hand_pos, reaction, current_reaction):
    await self.send_update_message(primary_player.name_player + " reveals a " +
                                    primary_player.cards[hand_pos] + " from their hand.")
    self.delete_reaction()
