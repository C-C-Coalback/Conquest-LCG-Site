async def forward_outpost(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if player_owning_card.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
        if not player_owning_card.check_for_trait_given_pos(planet_pos, unit_pos, "Drone"):
            player_owning_card.get_card_given_pos(planet_pos, unit_pos).sweep_next += 2
            self.action_cleanup()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is a Drone unit.")
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                          "Card is not an army unit.")
