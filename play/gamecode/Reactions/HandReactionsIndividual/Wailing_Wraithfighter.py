async def wailing_wraithfighter(self, name, game_update_string, primary_player, secondary_player, hand_pos, reaction, current_reaction):
    hand_pos = int(game_update_string[2])
    primary_player.discard_card_from_hand(hand_pos)
    num, planet_pos, unit_pos = self.reactions_needing_resolving[0].get_position_unit_triggering()
    if primary_player.search_card_at_planet(planet_pos, "The Mask of Jain Zar"):
        self.create_reaction("The Mask of Jain Zar", primary_player.name_player,
                                (int(secondary_player.number), planet_pos, unit_pos))
    self.delete_reaction()
