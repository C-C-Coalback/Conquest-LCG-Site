async def clogged_with_corpses(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if primary_player.get_number() == game_update_string[1]:
        if primary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Termagant"):
            primary_player.sacrifice_card_in_play(planet_pos, unit_pos)
            self.action_object.misc_counter += 1
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is not a Termagant unit.")
