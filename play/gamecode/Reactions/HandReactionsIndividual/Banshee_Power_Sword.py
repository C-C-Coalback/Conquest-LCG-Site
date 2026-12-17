async def banshee_power_sword(self, name, game_update_string, primary_player, secondary_player, hand_pos, reaction, current_reaction):
    hand_pos = int(game_update_string[2])
    primary_player.discard_card_from_hand(hand_pos)
    self.banshee_power_sword_extra_attack += 1
