async def shard_of_the_deceiver(self, name, game_update_string, primary_player, secondary_player, hand_pos, reaction, current_reaction):
    primary_player.discard_card_from_hand(int(game_update_string[2]))
    if not primary_player.cards:
        num, planet_pos, unit_pos = self.reactions_needing_resolving[0].get_position_unit_triggering()
        primary_player.add_card_in_play_to_discard(planet_pos, unit_pos)
    self.delete_reaction()
