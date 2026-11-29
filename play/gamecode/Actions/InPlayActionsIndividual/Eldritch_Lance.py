async def eldritch_lance(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == "1":
        player_being_hit = self.p1
    else:
        player_being_hit = self.p2
    if planet_pos == self.action_object.misc_target_planet:
        if player_being_hit.get_faction_given_pos(planet_pos, unit_pos) == "Necrons":
            player_being_hit.remove_damage_from_pos(planet_pos, unit_pos, 1, healing=True)
            self.action_cleanup()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is not a Necrons unit.")
