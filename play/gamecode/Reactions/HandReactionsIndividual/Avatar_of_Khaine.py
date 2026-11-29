async def avatar_of_khaine(self, name, game_update_string, primary_player, secondary_player, hand_pos, reaction, current_reaction):
    primary_player.discard_card_from_hand(int(game_update_string[2]))
    self.delete_reaction()
