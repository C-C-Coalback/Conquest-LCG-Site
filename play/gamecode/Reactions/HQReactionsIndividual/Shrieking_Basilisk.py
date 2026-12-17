async def shrieking_basilisk(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction):
    if player_owning_card.get_card_type_given_pos(-2, unit_pos) == "Support":
        if player_owning_card.get_ability_given_pos(planet_pos, unit_pos) == "Reveal The Blade":
            primary_player.discard_card_at_random()
            primary_player.discard_card_at_random()
        player_owning_card.exhaust_given_pos(-2, unit_pos, card_effect=True)
        self.mask_jain_zar_check_reactions(primary_player, secondary_player)
        self.delete_reaction()
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                          current_reaction + " can only target supports.")
